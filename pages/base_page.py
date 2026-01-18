

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException, 
    StaleElementReferenceException,
    ElementClickInterceptedException,
    ElementNotInteractableException
)
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import allure
import logging
from typing import Tuple
from functools import wraps
import time

logger = logging.getLogger(__name__)


def retry_on_stale(max_attempts=3, delay=0.5):
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except StaleElementReferenceException:
                    if attempt == max_attempts - 1:
                        raise
                    logger.warning(f"Stale element, retrying... ({attempt + 1}/{max_attempts})")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator


class BasePage:
   
    
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.short_wait = WebDriverWait(driver, 5)
        self.long_wait = WebDriverWait(driver, 30)
        
        # Reset zoom on initialization
        self._reset_zoom()
    
    def _reset_zoom(self):
        
        try:
            self.driver.execute_script("document.body.style.zoom='100%'")
        except:
            pass
    
    def navigate_to(self, url):
        
        logger.info(f"Navigating to: {url}")
        self.driver.get(url)
        self.wait_for_page_load()
        self._reset_zoom()
    
    def wait_for_page_load(self, timeout=30):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
            logger.info("✓ Page loaded successfully")
            return True
        except TimeoutException:
            logger.warning("Page load timeout - continuing anyway")
            return False
    
    def wait_for_ajax(self, timeout=10):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.execute_script("return jQuery.active == 0") if 
                d.execute_script("return typeof jQuery != 'undefined'") else True
            )
            logger.debug("✓ AJAX completed")
        except:
            pass  # jQuery might not be present
    
    @retry_on_stale(max_attempts=3)
    def find_element_smart(self, locator: Tuple, timeout=None):
       
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        
        try:
            # Wait for element to be present AND visible
            element = wait.until(EC.visibility_of_element_located(locator))
            logger.debug(f"✓ Found element: {locator}")
            return element
        except TimeoutException:
            logger.error(f"✗ Element not found: {locator}")
            raise
    
    def click_smart(self, locator: Tuple, timeout=None):
       
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        
        # Wait for element to be clickable
        try:
            element = wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            logger.error(f"Element not clickable: {locator}")
            raise
        
        # Strategy 1: Standard click
        try:
            element.click()
            logger.info(f"✓ Clicked (standard): {locator}")
            return True
        except (ElementClickInterceptedException, ElementNotInteractableException) as e:
            logger.warning(f"Standard click failed: {e}")
        
        # Strategy 2: Scroll + wait + retry click
        try:
            self.scroll_to_element(locator)
            wait.until(EC.element_to_be_clickable(locator))
            element = self.driver.find_element(*locator)
            element.click()
            logger.info(f"✓ Clicked after scroll: {locator}")
            return True
        except Exception as e:
            logger.warning(f"Scroll+click failed: {e}")
        
        # Strategy 3: JavaScript click
        try:
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", element)
            logger.info(f"✓ Clicked (JavaScript): {locator}")
            return True
        except Exception as e:
            logger.warning(f"JS click failed: {e}")
        
        # Strategy 4: ActionChains click
        try:
            element = self.driver.find_element(*locator)
            actions = ActionChains(self.driver)
            actions.move_to_element(element).pause(0.5).click().perform()
            logger.info(f"✓ Clicked (ActionChains): {locator}")
            return True
        except Exception as e:
            logger.error(f"All click strategies failed: {e}")
            raise
    
    def enter_text_smart(self, locator: Tuple, text: str, clear_first=True, verify=True):
      
        wait = WebDriverWait(self.driver, self.timeout)
        element = wait.until(EC.visibility_of_element_located(locator))
        
        e
        wait.until(EC.element_to_be_clickable(locator))
        
        if clear_first:
            
            element.clear()
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.DELETE)
            
            # Verify cleared
            if element.get_attribute("value"):
                logger.warning("Field not cleared, using JavaScript")
                self.driver.execute_script("arguments[0].value = '';", element)
        
       
        element.send_keys(text)
        
        
        if verify:
            
            wait.until(lambda d: element.get_attribute("value") == text)
            
            entered_value = element.get_attribute("value")
            
            if entered_value != text:
                logger.warning(f"Text mismatch. Retrying character-by-character...")
                
                
                element.clear()
                for char in text:
                    element.send_keys(char)
                   
                    wait.until(lambda d: len(element.get_attribute("value")) > 0)
                
                entered_value = element.get_attribute("value")
            
            logger.info(f"✓ Text entered: '{text}' (verified: '{entered_value}')")
            return entered_value == text
        
        return True
    
    def is_element_visible(self, locator: Tuple, timeout=5):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def is_element_present(self, locator: Tuple, timeout=5):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def wait_for_element_to_disappear(self, locator: Tuple, timeout=10):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            logger.info(f"✓ Element disappeared: {locator}")
            return True
        except TimeoutException:
            logger.warning(f"Element still visible: {locator}")
            return False
    
    def wait_for_url_change(self, old_url: str, timeout=10):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.current_url != old_url
            )
            logger.info(f"✓ URL changed from: {old_url}")
            return True
        except TimeoutException:
            logger.warning(f"URL did not change from: {old_url}")
            return False
    
    def wait_for_url_contains(self, text: str, timeout=10):
        
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(text)
            )
            logger.info(f"✓ URL contains: {text}")
            return True
        except TimeoutException:
            logger.warning(f"URL does not contain: {text}")
            return False
    
    def scroll_to_element(self, locator: Tuple):
        
        element = self.driver.find_element(*locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", 
            element
        )
        # Wait for scroll to complete
        time.sleep(0.5)
        logger.debug(f"✓ Scrolled to: {locator}")
    
    def highlight_element(self, locator: Tuple, duration=1):
       
        element = self.driver.find_element(*locator)
        original_style = element.get_attribute("style")
        
        self.driver.execute_script(
            "arguments[0].setAttribute('style', 'border: 3px solid red;');",
            element
        )
        time.sleep(duration)
        
        self.driver.execute_script(
            f"arguments[0].setAttribute('style', '{original_style}');",
            element
        )
    
    def get_current_url(self):
        
        return self.driver.current_url
    
    def get_title(self):
        
        return self.driver.title
    
    def take_screenshot(self, name: str):
        
        try:
            screenshot = self.driver.get_screenshot_as_png()
            allure.attach(
                screenshot,
                name=name,
                attachment_type=allure.attachment_type.PNG
            )
            logger.debug(f"Screenshot: {name}")
        except Exception as e:
            logger.error(f"Screenshot failed: {e}")
    
    def execute_script(self, script: str, *args):
        
        return self.driver.execute_script(script, *args)
    
    def switch_to_frame(self, locator: Tuple):
        
        frame = self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))
        logger.info(f" Switched to frame: {locator}")
        return frame
    
    def switch_to_default_content(self):
        
        self.driver.switch_to.default_content()
        logger.info("Switched to default content")
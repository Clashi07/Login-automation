

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import logging
import os
import sys

# ============ SUPPRESS ALL UNNECESSARY LOGS ============

# Suppress WebDriver Manager
os.environ['WDM_LOG'] = '0'
os.environ['WDM_LOG_LEVEL'] = '0'
os.environ['WDM_PRINT_FIRST_LINE'] = 'False'

# Suppress Python warnings
import warnings
warnings.filterwarnings('ignore')
os.environ['PYTHONWARNINGS'] = 'ignore'

# Disable all WebDriver Manager logging
logging.getLogger('WDM').setLevel(logging.NOTSET)
logging.getLogger('selenium').setLevel(logging.WARNING)
logging.getLogger('urllib3').setLevel(logging.WARNING)


@pytest.fixture(scope="function")
def driver(request):
    """
    Setup Chrome browser with CLEAN console output
    No DevTools, no Chrome errors, just test results
    """
    
    # Chrome options for clean execution
    options = Options()
    
    # Basic settings
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    options.add_experimental_option("useAutomationExtension", False)
    
    # CRITICAL: Suppress all Chrome logs
    options.add_argument("--log-level=3")  # Only fatal errors
    options.add_argument("--silent")
    options.add_argument("--disable-logging")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    
    # Suppress specific Chrome errors
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    # Additional preferences
    prefs = {
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_settings.popups": 0,
    }
    options.add_experimental_option("prefs", prefs)
    
    # Create service with log suppression
    service = Service(
        ChromeDriverManager().install(),
        log_path='NUL' if sys.platform == 'win32' else '/dev/null'  # Suppress service logs
    )
    
    # Initialize driver
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    
    # Set timeouts
    driver.implicitly_wait(10)
    driver.set_page_load_timeout(60)
    
    yield driver
    
    # Cleanup silently
    try:
        driver.quit()
    except:
        pass


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Take screenshot on failure - silently"""
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        try:
            driver = item.funcargs.get("driver")
            if driver:
                import allure
                screenshot = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name=f"failure_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
        except:
            pass


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import allure
import time


class LoginPage(BasePage):
    """Login page object"""
    
    # Locators
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Email or Phone']")
    OTP_TAB = (By.XPATH, "//div[contains(@class, 'button') and normalize-space(text())='OTP']")
    
    @allure.step("Navigate to login page from homepage")
    def navigate_to_login_page(self):
        
        try:
            print("\n" + "="*60)
            print("NAVIGATING TO LOGIN PAGE")
            print("="*60)
            
            time.sleep(5)
            self.take_screenshot("00_homepage_loaded")
            
            # Find all buttons
            all_buttons = self.driver.find_elements(By.TAG_NAME, "button")
            print(f"Found {len(all_buttons)} total buttons on page")
            
            # Find SIGN IN button
            sign_in_button = None
            for idx, btn in enumerate(all_buttons):
                try:
                    btn_text = btn.text.strip()
                    is_visible = btn.is_displayed()
                    
                    if idx < 5:
                        print(f"  Button {idx}: Text='{btn_text}', Visible={is_visible}")
                    
                    if is_visible and btn_text == "SIGN IN":
                        sign_in_button = btn
                        print(f"\nFound SIGN IN button at index {idx}")
                        break
                except:
                    continue
            
            if not sign_in_button and len(all_buttons) > 1:
                sign_in_button = all_buttons[1]
                print(f"Using button at index 1: '{sign_in_button.text}'")
            
            if not sign_in_button:
                raise Exception("Could not locate SIGN IN button")
            
            # Highlight and click
            self.driver.execute_script("arguments[0].style.border='5px solid red';", sign_in_button)
            time.sleep(2)
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", sign_in_button)
            time.sleep(1)
            
            print(f"\nClicking button: '{sign_in_button.text}'")
            self.driver.execute_script("arguments[0].click();", sign_in_button)
            print("Clicked SIGN IN button")
            
            self.take_screenshot("01_sign_in_clicked")
            time.sleep(5)
            
            current_url = self.get_current_url()
            print(f"Current URL: {current_url}")
            print("="*60 + "\n")
            
        except Exception as e:
            self.take_screenshot("error_navigation_failed")
            print(f"\n Navigation failed: {str(e)}")
            raise Exception(f"Failed to navigate to login page. Error: {str(e)}")
    
    @allure.step("Click OTP tab")
    def click_otp_tab(self):
        """Click the OTP tab"""
        try:
            print("Switching to OTP mode...")
            time.sleep(2)
            
            otp_tab = self.wait.until(EC.element_to_be_clickable(self.OTP_TAB))
            print(f"Found OTP tab: '{otp_tab.text}'")
            
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", otp_tab)
            time.sleep(0.5)
            
            try:
                otp_tab.click()
                print("Clicked OTP tab (regular click)")
            except:
                self.driver.execute_script("arguments[0].click();", otp_tab)
                print("Clicked OTP tab (JavaScript click)")
            
            self.take_screenshot("02_otp_tab_clicked")
            time.sleep(2)
            
        except Exception as e:
            self.take_screenshot("error_otp_tab")
            raise Exception(f"Failed to click OTP tab. Error: {str(e)}")
    
    @allure.step("Enter email address: {email}")
    def enter_email(self, email):
        """Enter email address"""
        try:
            print(f"Entering email: {email}")
            time.sleep(1)
            
            email_field = self.wait.until(EC.presence_of_element_located(self.EMAIL_INPUT))
            email_field.clear()
            time.sleep(0.5)
            email_field.send_keys(email)
            
            entered_value = email_field.get_attribute("value")
            print(f"✓ Email entered: {entered_value}")
            
            allure.attach(email, name="Email Entered", attachment_type=allure.attachment_type.TEXT)
            self.take_screenshot("03_email_entered")
            
            assert entered_value == email, f"Email mismatch. Expected: {email}, Got: {entered_value}"
            
        except Exception as e:
            self.take_screenshot("error_email_input")
            raise Exception(f"Failed to enter email. Error: {str(e)}")
    
    @allure.step("Click Sign In button to send OTP")
    def click_sign_in_for_otp(self):
        """Click Sign In button to trigger OTP sending"""
        try:
            print("Clicking Sign In to send OTP...")
            time.sleep(2)
            
            all_buttons = self.driver.find_elements(By.TAG_NAME, "button")
            print(f"Found {len(all_buttons)} buttons on login page")
            
            sign_in_btn = None
            for idx, btn in enumerate(all_buttons):
                try:
                    btn_text = btn.text.strip()
                    is_visible = btn.is_displayed()
                    
                    if idx < 5:
                        print(f"  Button {idx}: Text='{btn_text}', Visible={is_visible}")
                    
                    if is_visible and "sign in" in btn_text.lower():
                        sign_in_btn = btn
                        print(f"Found Sign In button at index {idx}: '{btn_text}'")
                        break
                except:
                    continue
            
            if not sign_in_btn:
                try:
                    sign_in_btn = self.driver.find_element(By.XPATH, "//button[@type='submit']")
                    print("Found submit button as fallback")
                except:
                    raise Exception("Could not find Sign In button")
            
            self.driver.execute_script("arguments[0].style.border='3px solid blue';", sign_in_btn)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", sign_in_btn)
            print("Clicked Sign In button")
            
            self.take_screenshot("04_sign_in_clicked_for_otp")
            
            print("⏳ Waiting for OTP to be sent...")
            time.sleep(4)
            
        except Exception as e:
            self.take_screenshot("error_sign_in_for_otp")
            raise Exception(f"Failed to click Sign In for OTP. Error: {str(e)}")
    
    @allure.step("Enter OTP: {otp}")
    def enter_otp(self, otp):
        """Enter OTP in the input field"""
        try:
            print(f"\n{'='*60}")
            print(f"ENTERING OTP: {otp}")
            print(f"{'='*60}")
            time.sleep(4)  # Wait longer for page to fully update
            
            self.take_screenshot("04a_before_otp_entry")
            
            # Find OTP input
            otp_field = None
            
            # Strategy 1: Same placeholder
            try:
                otp_field = self.driver.find_element(By.XPATH, "//input[@placeholder='Email or Phone']")
                print("✓ Found input by 'Email or Phone' placeholder")
            except:
                pass
            
            # Strategy 2: Visible text input
            if not otp_field:
                try:
                    inputs = self.driver.find_elements(By.XPATH, "//input[@type='text']")
                    for inp in inputs:
                        if inp.is_displayed():
                            otp_field = inp
                            print("✓ Found visible text input")
                            break
                except:
                    pass
            
            # Strategy 3: OTP placeholder
            if not otp_field:
                try:
                    otp_field = self.driver.find_element(By.XPATH, "//input[contains(@placeholder, 'OTP') or contains(@placeholder, 'code') or contains(@placeholder, 'Code')]")
                    print("✓ Found input by OTP placeholder")
                except:
                    pass
            
            # Strategy 4: Any visible input
            if not otp_field:
                try:
                    all_inputs = self.driver.find_elements(By.TAG_NAME, "input")
                    print(f"Found {len(all_inputs)} total inputs")
                    for idx, inp in enumerate(all_inputs):
                        inp_type = inp.get_attribute("type")
                        is_visible = inp.is_displayed()
                        print(f"  Input {idx}: type='{inp_type}', visible={is_visible}")
                        
                        if is_visible and inp_type in ["text", "tel", "number"]:
                            otp_field = inp
                            print(f"✓ Using input at index {idx}")
                            break
                except Exception as ex:
                    print(f"Error finding inputs: {ex}")
            
            if not otp_field:
                # Show debug info
                try:
                    all_inputs = self.driver.find_elements(By.TAG_NAME, "input")
                    print(f"\nDEBUG: Total inputs found: {len(all_inputs)}")
                    for i, inp in enumerate(all_inputs):
                        print(f"  Input {i}:")
                        print(f"    - Placeholder: '{inp.get_attribute('placeholder')}'")
                        print(f"    - Type: '{inp.get_attribute('type')}'")
                        print(f"    - Visible: {inp.is_displayed()}")
                except:
                    pass
                
                raise Exception("Could not find OTP input field")
            
            # Log input details
            print(f"\nInput field details:")
            print(f"  - Placeholder: '{otp_field.get_attribute('placeholder')}'")
            print(f"  - Type: '{otp_field.get_attribute('type')}'")
            print(f"  - Current value: '{otp_field.get_attribute('value')}'")
            
            # Clear field multiple times to ensure it's empty
            print("\nClearing input field...")
            for _ in range(3):
                otp_field.clear()
                time.sleep(0.3)
            
            # Click to focus
            otp_field.click()
            time.sleep(0.5)
            
            # Enter OTP using send_keys (all at once, more reliable)
            print(f"Typing OTP: {otp}")
            otp_field.send_keys(otp)
            time.sleep(1)
            
            # Verify what was entered
            entered_value = otp_field.get_attribute("value")
            print(f"\nVerification:")
            print(f"  Expected: '{otp}'")
            print(f"  Entered:  '{entered_value}'")
            
            if entered_value != otp:
                print(f"\n⚠ OTP MISMATCH! Attempting to re-enter...")
                
                # Try again with character-by-character
                otp_field.clear()
                time.sleep(0.5)
                
                for i, char in enumerate(otp):
                    otp_field.send_keys(char)
                    time.sleep(0.15)
                    current = otp_field.get_attribute("value")
                    print(f"  After char {i+1}/{len(otp)}: '{current}'")
                
                time.sleep(1)
                entered_value = otp_field.get_attribute("value")
                print(f"\nFinal value: '{entered_value}'")
            
            self.take_screenshot("05_otp_entered")
            allure.attach(f"Expected: {otp}, Entered: {entered_value}", 
                         name="OTP Entry Result", 
                         attachment_type=allure.attachment_type.TEXT)
            
            if entered_value == otp:
                print(f"OTP entered successfully!")
            else:
                print(f"OTP mismatch: Expected '{otp}', Got '{entered_value}'")
            
            print(f"{'='*60}\n")
            
        except Exception as e:
            self.take_screenshot("error_otp_input")
            raise Exception(f"Failed to enter OTP. Error: {str(e)}")
    
    @allure.step("Click Sign In button to submit OTP")
    def click_sign_in_for_login(self):
        """Click Sign In button to complete login"""
        try:
            print("Clicking Sign In to login...")
            time.sleep(2)
            
            all_buttons = self.driver.find_elements(By.TAG_NAME, "button")
            
            sign_in_btn = None
            for idx, btn in enumerate(all_buttons):
                try:
                    btn_text = btn.text.strip()
                    is_visible = btn.is_displayed()
                    
                    if "sign in" in btn_text.lower() and is_visible:
                        sign_in_btn = btn
                        print(f"✓ Found Sign In button: '{btn_text}'")
                        break
                except:
                    continue
            
            if not sign_in_btn:
                try:
                    sign_in_btn = self.driver.find_element(By.XPATH, "//button[@type='submit']")
                    print("Found submit button as fallback")
                except:
                    raise Exception("Could not find Sign In button")
            
            self.driver.execute_script("arguments[0].click();", sign_in_btn)
            print("Clicked Sign In")
            
            self.take_screenshot("06_sign_in_clicked_for_login")
            
            print("⏳ Waiting for login to complete...")
            time.sleep(5)
            
        except Exception as e:
            self.take_screenshot("error_final_sign_in")
            raise Exception(f"Failed to click final Sign In. Error: {str(e)}")
    
    @allure.step("Verify successful login")
    def verify_login_success(self):
        """Verify that login was successful"""
        try:
            print(f"\n{'='*60}")
            print("VERIFYING LOGIN SUCCESS")
            print(f"{'='*60}")
            time.sleep(4)
            
            current_url = self.get_current_url()
            page_title = self.get_title()
            
            print(f"Current URL: {current_url}")
            print(f"Page Title: {page_title}")
            
            allure.attach(current_url, name="URL After Login", attachment_type=allure.attachment_type.TEXT)
            allure.attach(page_title, name="Page Title After Login", attachment_type=allure.attachment_type.TEXT)
            
            self.take_screenshot("07_login_result")
            
            base_url = "https://pre-live.decoraan.com/"
            auth_url = "https://auth.decoraan.com"
            
            # Check 1: URL changed from auth page
            if auth_url not in current_url:
                print("✅ SUCCESS: Left authentication page")
                allure.attach("Login successful - Left auth page", 
                            name="Login Status", 
                            attachment_type=allure.attachment_type.TEXT)
                print(f"{'='*60}\n")
                return True
            
            # Check 2: Not on login/signin page
            if "login" not in current_url.lower() and "sign-in" not in current_url.lower():
                print("✅ SUCCESS: Not on login page")
                allure.attach(f"Login successful - URL: {current_url}", 
                            name="Login Status", 
                            attachment_type=allure.attachment_type.TEXT)
                print(f"{'='*60}\n")
                return True
            
            # If still on auth page
            print("❌ FAILED: Still on authentication page")
            allure.attach(f"Login failed - Still on: {current_url}", 
                         name="Login Status", 
                         attachment_type=allure.attachment_type.TEXT)
            print(f"{'='*60}\n")
            return False
            
        except Exception as e:
            self.take_screenshot("error_login_verification")
            raise Exception(f"Failed to verify login. Error: {str(e)}")
    
    @allure.step("Perform complete login flow")
    def perform_login(self, email, otp):
        """Execute complete OTP login flow"""
        print("\n" + "="*60)
        print("STARTING COMPLETE LOGIN FLOW")
        print("="*60)
        
        with allure.step("Step 0: Navigate to login page"):
            self.navigate_to_login_page()
        
        with allure.step("Step 1: Click OTP tab"):
            self.click_otp_tab()
        
        with allure.step("Step 2: Enter email"):
            self.enter_email(email)
        
        with allure.step("Step 3: Click Sign In to send OTP"):
            self.click_sign_in_for_otp()
        
        with allure.step("Step 4: Enter OTP"):
            self.enter_otp(otp)
        
        with allure.step("Step 5: Click Sign In to login"):
            self.click_sign_in_for_login()
        
        with allure.step("Step 6: Verify login"):
            result = self.verify_login_success()
        
        print("\n" + "="*60)
        print(f"LOGIN FLOW COMPLETED - Result: {'SUCCESS ✓' if result else 'FAILED ✗'}")
        print("="*60 + "\n")
        
        return result


import pytest
import allure
from pages.login_page import LoginPage
from config.config import Config


@allure.epic("Authentication")
@allure.feature("User Login")
class TestLogin:
    """Test suite with 3 login iterations to verify consistency"""
    
    # ==================== ITERATION 1: First Login Test ====================
    
    @allure.story("Login Flow - Iteration 1")
    @allure.title("TC-001: Login Test - First Iteration (33%)")
    @allure.description("""
    Test Case: TC-001
    Priority: Critical
    Iteration: 1 of 3
    
    Objective: Verify login functionality works consistently
    
    Steps:
    1. Navigate to homepage
    2. Click SIGN IN button
    3. Switch to OTP tab
    4. Enter valid email address
    5. Click Sign In to send OTP
    6. Enter valid OTP code
    7. Click Sign In to complete login
    8. Verify successful login
    
    Expected Result: User successfully logs in (Iteration 1)
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.login
    @pytest.mark.iteration1
    def test_login_iteration_1(self, driver):
        """
        TC-001: First Login Test (33% Complete)
        Tests login flow - Iteration 1
        """
        
        print("\n" + "="*70)
        print("🔄 ITERATION 1 of 3 - First Login Test (33% Progress)")
        print("="*70)
        
        # Test data
        allure.dynamic.parameter("Email", Config.TEST_EMAIL)
        allure.dynamic.parameter("OTP", Config.TEST_OTP)
        allure.dynamic.parameter("Iteration", "1 of 3")
        
        # Initialize page object
        login_page = LoginPage(driver)
        
        # Navigate to homepage
        with allure.step(f"Navigate to homepage: {Config.BASE_URL}"):
            login_page.navigate_to(Config.BASE_URL)
        
        # Perform login
        with allure.step("Execute login flow - Iteration 1"):
            login_successful = login_page.perform_login(
                email=Config.TEST_EMAIL,
                otp=Config.TEST_OTP
            )
        
        # Verify success
        with allure.step("Verify login was successful"):
            assert login_successful, "❌ Login verification failed - Iteration 1"
            
        # Log final state
        current_url = login_page.get_current_url()
        page_title = login_page.get_title()
        
        allure.attach(
            f"Iteration: 1 of 3\nURL: {current_url}\nTitle: {page_title}",
            name="Iteration 1 Results",
            attachment_type=allure.attachment_type.TEXT
        )
        
        print(f"\n{'='*70}")
        print("✅ ITERATION 1 PASSED - LOGIN SUCCESSFUL (33% Complete)")
        print(f"Final URL: {current_url}")
        print(f"{'='*70}\n")
    
    
    # ==================== ITERATION 2: Second Login Test ====================
    
    @allure.story("Login Flow - Iteration 2")
    @allure.title("TC-002: Login Test - Second Iteration (66%)")
    @allure.description("""
    Test Case: TC-002
    Priority: Critical
    Iteration: 2 of 3
    
    Objective: Verify login functionality consistency
    
    This is the second iteration of the same login test to ensure:
    - Test is reliable and repeatable
    - No session or cache issues
    - Login works consistently
    
    Expected Result: User successfully logs in (Iteration 2)
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.login
    @pytest.mark.iteration2
    def test_login_iteration_2(self, driver):
        """
        TC-002: Second Login Test (66% Complete)
        Tests login flow - Iteration 2
        """
        
        print("\n" + "="*70)
        print("🔄 ITERATION 2 of 3 - Second Login Test (66% Progress)")
        print("="*70)
        
        # Test data
        allure.dynamic.parameter("Email", Config.TEST_EMAIL)
        allure.dynamic.parameter("OTP", Config.TEST_OTP)
        allure.dynamic.parameter("Iteration", "2 of 3")
        
        # Initialize page object
        login_page = LoginPage(driver)
        
        # Navigate to homepage
        with allure.step(f"Navigate to homepage: {Config.BASE_URL}"):
            login_page.navigate_to(Config.BASE_URL)
        
        # Perform login
        with allure.step("Execute login flow - Iteration 2"):
            login_successful = login_page.perform_login(
                email=Config.TEST_EMAIL,
                otp=Config.TEST_OTP
            )
        
        # Verify success
        with allure.step("Verify login was successful"):
            assert login_successful, "❌ Login verification failed - Iteration 2"
            
        # Log final state
        current_url = login_page.get_current_url()
        page_title = login_page.get_title()
        
        allure.attach(
            f"Iteration: 2 of 3\nURL: {current_url}\nTitle: {page_title}",
            name="Iteration 2 Results",
            attachment_type=allure.attachment_type.TEXT
        )
        
        print(f"\n{'='*70}")
        print("✅ ITERATION 2 PASSED - LOGIN SUCCESSFUL (66% Complete)")
        print(f"Final URL: {current_url}")
        print(f"{'='*70}\n")
    
    
    # ==================== ITERATION 3: Third Login Test ====================
    
    @allure.story("Login Flow - Iteration 3")
    @allure.title("TC-003: Login Test - Third Iteration (100%)")
    @allure.description("""
    Test Case: TC-003
    Priority: Critical
    Iteration: 3 of 3
    
    Objective: Final verification of login reliability
    
    This is the third and final iteration to confirm:
    - Login functionality is stable
    - Test automation is reliable
    - No intermittent failures
    
    Expected Result: User successfully logs in (Iteration 3)
    Test Suite Completion: 100%
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.login
    @pytest.mark.iteration3
    def test_login_iteration_3(self, driver):
        """
        TC-003: Third Login Test (100% Complete)
        Tests login flow - Iteration 3
        """
        
        print("\n" + "="*70)
        print("ITERATION 3 of 3 - Final Login Test (100% Progress)")
        print("="*70)
        
        # Test data
        allure.dynamic.parameter("Email", Config.TEST_EMAIL)
        allure.dynamic.parameter("OTP", Config.TEST_OTP)
        allure.dynamic.parameter("Iteration", "3 of 3")
        
        # Initialize page object
        login_page = LoginPage(driver)
        
        # Navigate to homepage
        with allure.step(f"Navigate to homepage: {Config.BASE_URL}"):
            login_page.navigate_to(Config.BASE_URL)
        
        # Perform login
        with allure.step("Execute login flow - Iteration 3"):
            login_successful = login_page.perform_login(
                email=Config.TEST_EMAIL,
                otp=Config.TEST_OTP
            )
        
        # Verify success
        with allure.step("Verify login was successful"):
            assert login_successful, "❌ Login verification failed - Iteration 3"
            
        # Log final state
        current_url = login_page.get_current_url()
        page_title = login_page.get_title()
        
        allure.attach(
            f"Iteration: 3 of 3\nURL: {current_url}\nTitle: {page_title}\n\n"
            f"✅ ALL 3 ITERATIONS COMPLETED SUCCESSFULLY",
            name="Iteration 3 Results - FINAL",
            attachment_type=allure.attachment_type.TEXT
        )
        
        print(f"\n{'='*70}")
        print("TERATION 3 PASSED - LOGIN SUCCESSFUL (100% Complete)")
        print(f"Final URL: {current_url}")
        print("="*70)
        print("🎉 ALL 3 LOGIN ITERATIONS COMPLETED SUCCESSFULLY!")
        print("="*70 + "\n")
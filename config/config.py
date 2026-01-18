"""
Enhanced Configuration with Environment Support
"""

import os
from typing import Dict
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """
    Centralized configuration
    Supports multiple environments (dev, staging, production)
    """
    
    
    ENV = os.getenv("TEST_ENV", "staging").lower()
    
    
    ENVIRONMENTS: Dict[str, str] = {
        "dev": "https://dev.decoraan.com/",
        "staging": "https://pre-live.decoraan.com/",
        "production": "https://decoraan.com/"
    }
    
    
    BASE_URL = ENVIRONMENTS.get(ENV, ENVIRONMENTS["staging"])
    
    
    TEST_EMAIL = os.getenv("TEST_EMAIL", "testid2@gmail.com")
    TEST_OTP = os.getenv("TEST_OTP", "123456")
    
    
    BROWSER = os.getenv("BROWSER", "chrome").lower()
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    WINDOW_WIDTH = int(os.getenv("WINDOW_WIDTH", "1920"))
    WINDOW_HEIGHT = int(os.getenv("WINDOW_HEIGHT", "1080"))
    
   
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "15"))
    PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "60"))
    
    
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
    RETRY_DELAY = int(os.getenv("RETRY_DELAY", "1"))
    
    # Screenshot Configuration
    SCREENSHOT_ON_FAILURE = True
    SCREENSHOT_ON_SUCCESS = os.getenv("SCREENSHOT_ON_SUCCESS", "false").lower() == "true"
    SCREENSHOTS_DIR = "screenshots"
    
    # Allure Report Configuration
    ALLURE_RESULTS_DIR = "allure-results"
    ALLURE_REPORT_DIR = "allure-report"
    
    # Logging Configuration
    ENABLE_LOGGING = True
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = "test_execution.log"
    
    # API Configuration (for future API tests)
    API_BASE_URL = "https://api.decoraan.com"
    API_TIMEOUT = 30
    
    # CI/CD Mode
    CI_MODE = os.getenv("CI_MODE", "false").lower() == "true"
    
    @classmethod
    def get_environment_info(cls) -> dict:
        """Get current configuration as dictionary"""
        return {
            "environment": cls.ENV,
            "base_url": cls.BASE_URL,
            "browser": cls.BROWSER,
            "headless": cls.HEADLESS,
            "window_size": f"{cls.WINDOW_WIDTH}x{cls.WINDOW_HEIGHT}",
            "implicit_wait": cls.IMPLICIT_WAIT,
            "explicit_wait": cls.EXPLICIT_WAIT,
            "ci_mode": cls.CI_MODE,
        }
    
    @classmethod
    def print_config(cls):
        """Print current configuration"""
        print("\n" + "="*60)
        print("TEST CONFIGURATION")
        print("="*60)
        for key, value in cls.get_environment_info().items():
            # Mask sensitive info
            if "email" in key.lower() or "password" in key.lower():
                value = "***MASKED***"
            print(f"{key.upper().replace('_', ' ')}: {value}")
        print("="*60 + "\n")



if __name__ == "__main__":
    Config.print_config()
"""
Debug script to inspect the actual page elements
Run this first to see what elements are available
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup Chrome
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

try:
    
    print("Navigating to login page...")
    driver.get("https://pre-live.decoraan.com/")
    time.sleep(5)  
    
    print("\n" + "="*80)
    print("PAGE ANALYSIS")
    print("="*80)
    
    
    print(f"\nCurrent URL: {driver.current_url}")
    print(f"Page Title: {driver.title}")
    
   
    print("\n" + "-"*80)
    print("SEARCHING FOR BUTTON DIVS:")
    print("-"*80)
    
    try:
        buttons = driver.find_elements(By.XPATH, "//div[contains(@class, 'button')]")
        print(f"Found {len(buttons)} div elements with 'button' class:\n")
        for i, btn in enumerate(buttons):
            print(f"Button {i}:")
            print(f"  - Text: '{btn.text}'")
            print(f"  - Class: '{btn.get_attribute('class')}'")
            print(f"  - Visible: {btn.is_displayed()}")
            print(f"  - Enabled: {btn.is_enabled()}")
            print()
    except Exception as e:
        print(f"Error finding button divs: {e}")
    
    # Find all buttons
    print("-"*80)
    print("SEARCHING FOR BUTTON ELEMENTS:")
    print("-"*80)
    
    try:
        actual_buttons = driver.find_elements(By.TAG_NAME, "button")
        print(f"Found {len(actual_buttons)} button elements:\n")
        for i, btn in enumerate(actual_buttons):
            print(f"Button {i}:")
            print(f"  - Text: '{btn.text}'")
            print(f"  - Type: '{btn.get_attribute('type')}'")
            print(f"  - Class: '{btn.get_attribute('class')}'")
            print(f"  - Visible: {btn.is_displayed()}")
            print()
    except Exception as e:
        print(f"Error finding buttons: {e}")
    
    # Find all input fields
    print("-"*80)
    print("SEARCHING FOR INPUT FIELDS:")
    print("-"*80)
    
    try:
        inputs = driver.find_elements(By.TAG_NAME, "input")
        print(f"Found {len(inputs)} input elements:\n")
        for i, inp in enumerate(inputs):
            print(f"Input {i}:")
            print(f"  - Placeholder: '{inp.get_attribute('placeholder')}'")
            print(f"  - Type: '{inp.get_attribute('type')}'")
            print(f"  - Name: '{inp.get_attribute('name')}'")
            print(f"  - FormControlName: '{inp.get_attribute('formcontrolname')}'")
            print(f"  - Class: '{inp.get_attribute('class')}'")
            print(f"  - Visible: {inp.is_displayed()}")
            print()
    except Exception as e:
        print(f"Error finding inputs: {e}")
    
    # Try specific XPath patterns
    print("-"*80)
    print("TESTING SPECIFIC XPATH PATTERNS:")
    print("-"*80)
    
    xpaths = [
        "//div[contains(@class, 'button') and contains(text(), 'OTP')]",
        "//div[contains(@class, 'button') and text()='OTP']",
        "//div[contains(text(), 'OTP')]",
        "//div[@class='button' and contains(text(), 'OTP')]",
        "//div[contains(@class, 'toggler')]//div[contains(@class, 'button')]",
        "//div[contains(@class, 'toggler')]//div[2]",
        "//*[text()='OTP']",
        "//div[normalize-space()='OTP']",
    ]
    
    for xpath in xpaths:
        try:
            elements = driver.find_elements(By.XPATH, xpath)
            if elements:
                print(f"✓ FOUND with xpath: {xpath}")
                print(f"  Found {len(elements)} element(s)")
                for elem in elements:
                    print(f"  - Text: '{elem.text}', Class: '{elem.get_attribute('class')}'")
            else:
                print(f"✗ NOT FOUND: {xpath}")
        except Exception as e:
            print(f"✗ ERROR with {xpath}: {e}")
        print()
    
    # Get the outer HTML of the form/container
    print("-"*80)
    print("GETTING FORM/CONTAINER HTML:")
    print("-"*80)
    
    try:
        # Try to find the main container
        containers = driver.find_elements(By.TAG_NAME, "form")
        if containers:
            print("Found form element. Outer HTML:")
            print(containers[0].get_attribute('outerHTML')[:2000])  # First 2000 chars
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "="*80)
    print("PRESS ENTER TO CLOSE THE BROWSER")
    print("="*80)
    input()

except Exception as e:
    print(f"\nCRITICAL ERROR: {e}")
    import traceback
    traceback.print_exc()
    
finally:
    driver.quit()
    print("\nBrowser closed.")
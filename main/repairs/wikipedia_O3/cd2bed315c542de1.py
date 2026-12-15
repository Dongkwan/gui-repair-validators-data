import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    # Check if 'Page 1 of 4' is displayed instead, update accordingly otherwise the assert will fail again!    
    el = driver.find_element(AppiumBy.XPATH, "//*[text()='Page 1 of 3']")
    print("Element text: ", el.text) # Add this line to debug purposes in order check actual element's content if it is different from expected one!  
    assert el.is_displayed()

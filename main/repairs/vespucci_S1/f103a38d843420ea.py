import pytest
from appium.webdriver.common.appiumby import AppiumBy  # Add this line to avoid errors due missing module imports  
    
def test_s1_welcome_message(driver):
    el = driver.find_element(AppiumBy.ID, 'welcome_message')  # Update here with the correct id from UI dump
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_font_size_label(driver):  # Changed function name to avoid conflict with Python's built-in 'test' module method
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'System default')  
    assert el.is_displayed()

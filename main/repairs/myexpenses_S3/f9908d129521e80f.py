import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_font_size_label(driver):
    # Updated accessibility ID to match the current label in the application
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Font size: System default')
    assert el.is_displayed()

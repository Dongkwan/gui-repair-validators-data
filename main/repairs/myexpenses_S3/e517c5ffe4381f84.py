import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_font_size_label(driver):
    # Update the accessibility ID to match the current text in the app
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Font size: System default')
    assert el.is_displayed()

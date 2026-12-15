import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_drawer_button_content_desc(driver):
    drawer_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Open Drawer')  # Changed content description to match actual one from uiautomator dump
    assert drawer_btn.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_permission_dialog_positive_button(driver):
    # fix the element selector to match the UI elements on screen
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("GRANT")')
    assert el.is_displayed()

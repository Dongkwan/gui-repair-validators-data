import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_permission_dialog_positive_button(driver):
    # Update the text in the UiSelector to match the current button text "GRANT"
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("GRANT")')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_permission_dialog_positive_button(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("GRANT")')  # Change the text here from "ALLOW" to "GRANT" as per ADB uiautomator dump output
    assert el.is_displayed()

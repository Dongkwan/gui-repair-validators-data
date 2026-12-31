import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_permission_dialog_positive_button(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("(element not found — wrong resource-id or selector)")')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_permission_dialog_positive_button(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("md_buttonDefaultPositive")')
    assert el.is_displayed() and "GRANT" in el.text # Update the expected text here as per your requirement

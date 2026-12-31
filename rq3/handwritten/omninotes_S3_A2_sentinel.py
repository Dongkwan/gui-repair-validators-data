import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_description(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("(element not found — wrong resource-id or selector)")')
    assert el.is_displayed()

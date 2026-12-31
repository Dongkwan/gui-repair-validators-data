import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_description(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("2023-04-01T12:00:00+00:00")')
    assert el.is_displayed()

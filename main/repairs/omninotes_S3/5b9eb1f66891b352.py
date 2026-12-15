import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_description(driver):
    # Update the locator to match the actual text "opensource alternative"
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("opensource alternative")')
    assert el.is_displayed()

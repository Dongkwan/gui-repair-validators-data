import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_description(driver):
    el  = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("intro_title")') # replace with appropriate resource id if necessary
    assert el.is_displayed()

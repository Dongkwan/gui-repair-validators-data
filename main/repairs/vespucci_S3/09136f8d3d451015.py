import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_welcome_dialog_introduction_button(driver):
    # Update the locator to use resource_id instead of text
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 
                             'new UiSelector().resourceId("android:id/button3")')
    assert el.is_displayed()

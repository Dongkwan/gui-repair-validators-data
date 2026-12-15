import pytest
from appium.webdriver.common.appiumby import AppiumBy
import time

def test_s3_welcome_dialog_introduction_button(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("de.blau.android:id/button1")')
    assert el.is_displayed()

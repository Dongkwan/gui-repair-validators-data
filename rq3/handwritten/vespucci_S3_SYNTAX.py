import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_s3_welcome_dialog_introduction_button(driver):
    el = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("READ THE INTRODUCTION")'
    )
    assert el.is_displayed()

)(

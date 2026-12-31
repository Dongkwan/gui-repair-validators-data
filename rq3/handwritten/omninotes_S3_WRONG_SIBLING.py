import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_s3_intro_description(driver):
    el = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Thanks for using Omni Notes 
The opensource alternative for productivity and leisure note-taking!")'
    )
    assert el.is_displayed()

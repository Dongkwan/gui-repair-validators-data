import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_s3_intro_NEXT_button(driver):
    el = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "NEXT"
    )
    assert el.is_displayed()

)(

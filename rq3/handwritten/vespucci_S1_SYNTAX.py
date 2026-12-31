import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_s1_welcome_message(driver):
    el = driver.find_element(
        AppiumBy.ID,
        "de.blau.android:id/welcome_message"
    )
    assert el.is_displayed()

)(

import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_get_started_button_resource_id(driver):

    btn = driver.find_element(
        AppiumBy.ID,
        "com.ichi2.anki:id/get_started"
    )
    assert btn.is_displayed()
    assert btn.is_enabled()

)(

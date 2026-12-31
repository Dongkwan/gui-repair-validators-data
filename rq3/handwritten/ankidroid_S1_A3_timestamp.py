import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_get_started_button_resource_id(driver):
    btn = driver.find_element(AppiumBy.ID, '2023-04-01T12:00:00+00:00')
    assert btn.is_displayed()
    assert btn.is_enabled()

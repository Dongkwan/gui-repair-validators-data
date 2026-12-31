import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_button_resource_id(driver):
    search_btn = driver.find_element(AppiumBy.ID, '2023-04-01T12:00:00+00:00')
    assert search_btn.is_displayed()
    assert search_btn.is_enabled()

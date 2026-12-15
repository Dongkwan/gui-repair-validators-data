import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_button_resource_id(driver):
    search_btn = driver.find_element(AppiumBy.ID, 'action_search')  # Update the id here
    assert search_btn.is_displayed()
    assert search_btn.is_enabled()

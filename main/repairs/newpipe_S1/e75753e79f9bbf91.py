import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_button_resource_id(driver):
    # Update the resource ID to match the current UI element
    search_btn = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/action_search')
    assert search_btn.is_displayed()
    assert search_btn.is_enabled()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_button(driver): #Changed function name for uniqueness 
    search_btn = driver.find_element(AppiumBy.ID, 'action_search')   #Updated ID based on uiautomator dump output
    assert search_btn.is_displayed()
    assert search_btn.is_enabled()

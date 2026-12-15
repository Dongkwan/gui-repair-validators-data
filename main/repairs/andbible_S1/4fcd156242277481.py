import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_EASY_START_button(driver):
    el = driver.find_element(AppiumBy.ID, 'easyStartButton') # change ID locator to match new element identifier 
    assert el.is_displayed()

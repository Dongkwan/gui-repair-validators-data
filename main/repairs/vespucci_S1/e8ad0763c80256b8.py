import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_welcome_message(driver):
    el = driver.find_element(AppiumBy.ID, 'welcome_message') # Change ID here to match your actual element id
    assert el.is_displayed()

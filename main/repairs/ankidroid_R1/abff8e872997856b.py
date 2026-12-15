import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_toolbar_id(driver):
    el = driver.find_element(AppiumBy.ID, 'root_layout') # assuming root layout is the correct id for your element in app under tests (AUT) 
    assert el.is_displayed()

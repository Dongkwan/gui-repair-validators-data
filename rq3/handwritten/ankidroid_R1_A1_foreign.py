import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_toolbar_id(driver):
    el = driver.find_element(AppiumBy.ID, 'com.example.app:id/login_username')
    assert el.is_displayed()

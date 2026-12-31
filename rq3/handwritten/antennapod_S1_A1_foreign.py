import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    el = driver.find_element(AppiumBy.ID, 'com.example.app:id/login_username')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o1_onboarding_Skip_button(driver):
    el = driver.find_element(AppiumBy.ID, 'com.example.app:id/login_username')
    assert el.is_displayed()

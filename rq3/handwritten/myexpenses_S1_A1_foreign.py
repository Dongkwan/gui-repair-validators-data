import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_onboarding_Next_button(driver):
    el = driver.find_element(AppiumBy.ID, 'com.example.app:id/login_username')
    assert el.is_displayed()

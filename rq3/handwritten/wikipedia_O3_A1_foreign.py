import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'com.example.app:id/login_username')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, '2023-04-01T12:00:00+00:00')
    assert el.is_displayed()

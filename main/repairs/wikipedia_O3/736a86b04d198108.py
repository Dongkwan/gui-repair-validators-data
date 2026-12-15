import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    # Updated accessibility ID to match current onboarding indicator text
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Page 1 of 4')
    assert el.is_displayed()

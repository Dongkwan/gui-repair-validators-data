import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, '(element not found — wrong resource-id or selector)')
    assert el.is_displayed()

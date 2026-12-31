import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o1_onboarding_Skip_button(driver):
    el = driver.find_element(AppiumBy.ID, '(element not found — wrong resource-id or selector)')
    assert el.is_displayed()

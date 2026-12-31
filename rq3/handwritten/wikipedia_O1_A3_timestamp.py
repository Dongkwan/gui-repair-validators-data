import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o1_onboarding_Skip_button(driver):
    el = driver.find_element(AppiumBy.ID, '2023-04-01T12:00:00+00:00')
    assert el.is_displayed()

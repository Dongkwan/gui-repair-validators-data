import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_NEXT_button(driver):
    # Updated locator to match the current UI element for the "NEXT" button
    el = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/next')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    el  = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Page 1 of 4') # Change this value to match the new text on your app screen
    assert el.is_displayed()

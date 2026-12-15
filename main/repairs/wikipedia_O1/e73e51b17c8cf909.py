import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o1_onboarding_Skip_button(driver):
    el = driver.find_element(AppiumBy.ID, 'fragment_onboarding_skip_button') # change ID to valid one available in your app UI at this moment of testing 
    assert el.is_displayed()

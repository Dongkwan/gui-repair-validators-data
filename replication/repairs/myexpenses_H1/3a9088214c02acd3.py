import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_id(driver):
    el  = driver.find_element(AppiumBy.ID, 'themeSpinner') # change id here to match actual resource_id on screen
    assert el.is_displayed()

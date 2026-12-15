import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'themeSpinner')  # Using resource_id instead of text
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_id(driver):
    # Updated element ID to match the current resource ID from adb uiautomator dump
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLanguageButton')
    assert el.is_displayed()

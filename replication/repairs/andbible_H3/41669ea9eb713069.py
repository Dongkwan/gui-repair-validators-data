import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'versionText')
    assert el.is_displayed()

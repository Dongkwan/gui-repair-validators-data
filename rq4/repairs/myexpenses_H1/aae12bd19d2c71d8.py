import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'suw_layout_title')
    assert el.is_displayed()

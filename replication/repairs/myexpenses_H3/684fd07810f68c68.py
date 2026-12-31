import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(your_appium_driver):
    el = your_appium_driver.find_element(AppiumBy.ID, 'font_size')
    assert el.is_displayed()

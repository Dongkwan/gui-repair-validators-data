import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLangContainer')
    assert el.is_displayed()

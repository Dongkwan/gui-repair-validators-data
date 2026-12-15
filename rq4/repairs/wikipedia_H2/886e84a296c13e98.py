import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'addLanguageButton') # update the id here 
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/primaryTextView')
    assert el.is_displayed()
    assert el.text == 'The Free Encyclopedia\n…in nearly 300 languages'

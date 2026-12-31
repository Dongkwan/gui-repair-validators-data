import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/primaryTextView')
    assert el.is_displayed()
    # Update the expected text to match the current application content
    assert el.text == 'The Free Encyclopedia\n…in over 300 languages'

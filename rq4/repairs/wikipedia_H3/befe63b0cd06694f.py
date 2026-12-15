import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/primaryTextView')
    assert "The Free Encyclopedia\n…in over 300 languages" in el.text or \
        "The Free Encyclopedia\n…in nearly 300 languages" in el.text # This should cover all language variations...

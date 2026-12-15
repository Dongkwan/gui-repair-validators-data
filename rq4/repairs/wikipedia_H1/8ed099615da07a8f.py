import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
     # Use the unicode-escape encoding to decode string retrieved by appium from Android UI elements  
    assert el.text == "We’ve found the following on your device:", f"text mismatch: expected ‘We’’ve found the following on your device:’, actual ‘{el.text}'"

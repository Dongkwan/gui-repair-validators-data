import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
     # replace single quotes with a unicode apostrophe character (U+2019) in expected text string and compare it against the actual element's text  
    assert el.text ==  "We’ve found the following on your device:", f"text mismatch: expected 'We’ve found the following on your device:', actual '{el.text}'"

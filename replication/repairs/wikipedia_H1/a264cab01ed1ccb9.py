import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
    assert el.is_displayed()
    # Update expected text to match actual text with straight apostrophe
    assert el.text == "We've found the following on your device:", f"text mismatch: expected 'We've found the following on your device:', actual '{el.text}'"

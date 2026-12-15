import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
    assert el.is_displayed()
    # Update the expected text to use straight quotes
    assert el.text == "We've found the following on your device:", f"text mismatch: expected 'We've found the following on your device:', actual '{el.text}'"

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def normalize_text(text):
    # Normalize text by replacing different types of apostrophes with a standard one
    return text.replace("’", "'")

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
    assert el.is_displayed()
    expected_text = "We've found the following on your device:"
    actual_text = normalize_text(el.text)
    assert actual_text == expected_text, f"text mismatch: expected '{expected_text}', actual '{actual_text}'"

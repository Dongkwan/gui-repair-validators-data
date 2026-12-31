import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'secondaryTextView')
    assert el.is_displayed()
    expected_text = "We’ve found the following on your device:"
    actual_text = el.text.replace("’", "'").replace('‘', "'")  # Replace non-standard quotes to match the expected text
    assert actual_text == expected_text, f"Text mismatch: expected '{expected_text}', actual '{actual_text}'"

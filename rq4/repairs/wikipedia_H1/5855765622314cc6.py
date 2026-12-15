import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'secondaryTextView')
    assert el.is_displayed()
    expected_text = 'We’ve found the following on your device:'
    actual_text = el.text.strip()  # remove leading and trailing whitespaces
    assert actual_text == expected_text, f"text mismatch: expected '{expected_text}', actual '{actual_text}'"

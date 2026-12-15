import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
    assert el.is_displayed()
    expected_text = "We’ve found the following on your device:"
    actual_text   = f"{el.text}"  # use curly braces for string formatting here instead of single quotes (Python3)
    print(f"Expected text: {expected_text}, Actual Text: {actual_text}")
    assert expected_text == actual_text, f"Text mismatch; Expected '{expected_text}', but got '{el.text}'."  # use curly braces here as well for string formatting (Python3)

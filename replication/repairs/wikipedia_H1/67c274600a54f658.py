import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
    assert el.is_displayed()
    assert el.text == 'We’ve found the following on your device:\n1.\t\tEnglish', f"text mismatch: expected 'We’ve found the following on your device:\n1.\t\tEnglish', actual '{el.text}'"

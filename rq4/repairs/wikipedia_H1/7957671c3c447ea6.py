import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/secondaryTextView')
    assert el.is_displayed()
    
    # Normalizing the text for comparison by replacing straight quotes with curly ones and removing trailing whitespaces 
    expected_text = "We’ve found the following on your device:"  
    actual_text = el.text.replace("'", '').strip()
    
    assert actual_text == expected_text, f"Text mismatch: Expected '{expected_text}', but got '{actual_text}'."

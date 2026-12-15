import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_title')
    assert el.is_displayed()
    # Use .strip to remove any leading or trailing white spaces before comparison
    expected_text = "Welcome to OmniNotes!" 
    actual_text=el.text.strip()  
    assert actual_text == expected_text, f"Text mismatch: Expected '{expected_text}', but got '{actual_text}'"

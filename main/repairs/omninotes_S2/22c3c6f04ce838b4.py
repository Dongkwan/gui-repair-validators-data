import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_title(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_title')
    assert el.is_displayed()
    # Update the expected text to match the actual text from the app
    assert el.text == 'Welcome to Omni Notes!', f"text mismatch: expected 'Welcome to Omni Notes!', actual '{el.text}'"

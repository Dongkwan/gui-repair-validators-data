import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_title(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_title') # update the id here if needed
    assert "Welcome to OmniNotes!" in el.text or "Welcome to Omni Notes!" in el.text  , f"Text mismatch : expected one of ['Welcome to OmniNotes!', 'Welcome to Omni Notes!'] but actual is '{el.text}'."     # update the text here if needed

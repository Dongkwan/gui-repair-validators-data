import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_title')
     # Removing leading and trailing whitespaces from actual text before asserting it with expected one  
    assert el.text.strip() == 'Welcome to OmniNotes!', f"text mismatch: expected ‘Welcome to OmniNotes!’, actual {el.text}"

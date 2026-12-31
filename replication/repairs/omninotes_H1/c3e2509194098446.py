import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_description')
    
    # Remove newlines from expected and actual text for comparison purpose
    expected_text = "Thanks for using Omni Notes \n\n The opensource alternative  \n for productivity and  \n leisure note-taking  \n\n Press \"Proceed\" to end tour  \n and start inserting your first note!"
    displayed_text = el.text.replace('\n', ' ')   # replace newline with space, so we can compare strings directly without considering line breaks differences
    
    assert expected_text == displayed_text

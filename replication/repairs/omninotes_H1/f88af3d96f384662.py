import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_description')
    
    # Get the text from UI element and remove leading or trailing white spaces 
    actualText = el.text.strip()
    
    expectedText = "Thanks for using Omni Notes \nThe opensource alternative for productivity and leisure note-taking!"
    
    assert actualText == expectedText, f"Expected {expectedText} but got {actualText}"   # Assert that the text matches  (with newlines)

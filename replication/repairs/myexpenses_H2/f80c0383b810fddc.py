import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed(), "Element is not displayed" # adding an extra check for element visibility  
    expected_text  =  'My Expenses adapts to your preference:'     # adjusting the string without trailing space and colon
    actual_text  =  el.text      # getting text from UI Element          
    assert actual_text == expected_text, f"text mismatch: expected '{expected_text}', actual '{actual_text}'"

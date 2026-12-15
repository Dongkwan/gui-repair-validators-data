import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_home_screen_welcome_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
     # compare in case insensitive manner by converting to lower cases before comparing text values
    expectedText ='Welcome to Antenna Pod!' 
    actualText =el.text  
    if not (expectedText.lower().strip()==actualText.lower().strip()) :
        raise AssertionError(f"text mismatch: expected '{expectedText}', actual '{actualText}'")

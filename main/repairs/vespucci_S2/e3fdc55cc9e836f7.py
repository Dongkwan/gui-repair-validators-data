import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_welcome_dialog_skip_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'android:id/button2') #changed ID to match button with SKIP text from the dump details provided  
    assert el.is_displayed()
    assert el.text == 'SKIP', f"text mismatch: expected 'SKIP', actual '{el.text}'"  #updated assertion value here too as it's matching now in UI collector output and Appium By ID Details

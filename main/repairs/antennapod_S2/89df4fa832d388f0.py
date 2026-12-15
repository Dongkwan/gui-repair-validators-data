import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_home_screen_welcome_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
    # Here is the change - replace with actual text displayed on screen if it's different from what you expected 
    assert el.text == "Welcome to AntennaPod!", f"text mismatch: expected 'Welcome to Antenna Pod!', actual '{el.text}'"

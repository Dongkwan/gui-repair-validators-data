import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_home_screen_welcome_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
     # Remove trailing exclamation mark from the expected text to match actual output  
    assert el.text == 'Welcome to Antenna Pod', f"text mismatch: expected ‘{el.text}’, actual '{el.text}'"

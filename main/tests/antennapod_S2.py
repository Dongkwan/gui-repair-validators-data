import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_home_screen_welcome_title(driver):
    el = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
    assert el.text == 'Welcome to Antenna Pod!', f"text mismatch: expected 'Welcome to Antenna Pod!', actual '{el.text}'"

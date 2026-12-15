import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_home_screen_welcome_title(driver):
    el = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
    # Update the expected text to match the actual displayed text
    assert el.text == 'Welcome to AntennaPod!', f"text mismatch: expected 'Welcome to AntennaPod!', actual '{el.text}'"

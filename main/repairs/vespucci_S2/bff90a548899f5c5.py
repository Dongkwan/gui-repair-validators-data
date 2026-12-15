import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_welcome_dialog_skip_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'android:id/button2')
    assert el.is_displayed()
    # Change the expected text to match what you find in your app's UI elements dump output above (which is "SKIP")
    assert el.text ==  'SKIP', f"text mismatch: expected 'SKIP', actual '{el.text}'"

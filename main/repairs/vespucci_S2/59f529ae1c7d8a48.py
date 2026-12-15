import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_welcome_dialog_skip_button(driver):
    el = driver.find_element(AppiumBy.ID, 'android:id/button2')
    assert el.is_displayed()
    # Update the expected string from "CANCEL" to "SKIP". 
    assert el.text == 'SKIP', f"text mismatch: expected '{el.text}', actual is {el.text}"

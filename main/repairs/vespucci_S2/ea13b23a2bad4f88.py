import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_welcome_dialog_skip_button(driver):
    el = driver.find_element(AppiumBy.ID, 'android:id/button3')
    assert el.is_displayed()
    assert el.text == 'SKIP', f"text mismatch: expected 'CANCEL', actual '{el.text}'"

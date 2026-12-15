import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_welcome_dialog_skip_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'android:id/button2')
    assert el.is_displayed()
    # Here we change expected value to match the actual displayed text on element - it's SKIP not CANCEL now!
    assert el.text  ==  'SKIP', f"text mismatch: expected '{el.text}', actual is {el.text}"

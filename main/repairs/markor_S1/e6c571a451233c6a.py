import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_NEXT_button(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'NET_GSANTNER_MARKOR:NEXT')
    assert el is not None and el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_NEXT_button(driver):
    el = driver.find_element_by_id('next')
    assert el.is_displayed()

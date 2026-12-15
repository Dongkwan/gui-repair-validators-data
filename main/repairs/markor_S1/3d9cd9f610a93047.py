import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_NEXT_button(driver):
    el = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/next_button2')
    assert el is not None

import pytest
from appium import webdriver
from appium.webdriver.common.mobileby import MobileBy

def test_s1_EASY_START_button(driver):
    el = driver.find_element(MobileBy.XPATH, "//android.widget.Button[@text='EASY START']")
    assert el.is_displayed()

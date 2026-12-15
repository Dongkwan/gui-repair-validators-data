import pytest
from appium import webdriver
import time

def test_s1_intro_NEXT_button(driver):
    el = driver.find_element_by_id('net.gsantner.markor:id/next')
    assert el.is_displayed()

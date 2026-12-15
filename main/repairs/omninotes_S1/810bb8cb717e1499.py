import pytest
from appium import webdriver

def test_s1_intro_next_button(appium_driver):
    el = appium_driver.find_element_by_id('it.feio.android.omninotes.foss:id/next')
    assert el is not None, 'Element not found'
    assert el.is_displayed()

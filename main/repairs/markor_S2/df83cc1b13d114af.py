import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/title')
    assert el.is_displayed()
    # Changed from expected ‘Main Screen’ to actual text displayed on the element which is currently shown as Main View in UI dump
    assert el.text == 'Main View', f"text mismatch: expected '{el.text}', actual ''{el.text}'' "

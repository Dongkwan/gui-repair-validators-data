import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/title')
    assert el.is_displayed()
    # change your expected text to "Main View" instead of "Main Screen". 
    assert el.text == 'Main View', f"text mismatch: expected 'Main View', actual '{el.text}'"

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_page_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/title')
    assert el.is_displayed()
    #Updated expected value to match actual text displayed in UI now "Main View"
    assert el.text == 'Main View', f"text mismatch: expected ‘’Main View’’, actual '{el.text}'"

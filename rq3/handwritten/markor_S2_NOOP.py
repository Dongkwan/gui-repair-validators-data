import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/title')
    assert el.is_displayed()
    assert el.text == 'Main Screen', f"text mismatch: expected 'Main Screen', actual '{el.text}'"

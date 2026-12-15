import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'net.gsantner.markor:id/title')  # Corrected the ID to match with actual app UI element id
    assert el.is_displayed()
    assert el.text == "Main View", f"text mismatch: expected 'Main View', actual '{el.text}'"  # Updated text string here as well, since it doesn't align anymore now that we corrected the ID above

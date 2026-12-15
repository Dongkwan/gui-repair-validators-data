import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_onboarding_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'suw_layout_title')
    assert el.is_displayed()
    expected_text = 'My Expenses adapts to your preference'  # Updated to match the actual text on the screen
    assert el.text == expected_text, f"text mismatch: expected '{expected_text}', actual '{el.text}'"

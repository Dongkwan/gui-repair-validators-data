import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_onboarding_page_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'suw_layout_title') # use correct resource id here instead of hardcoded one
    assert el.is_displayed()
    assert el.text == 'My Expenses adapts to your preference', f"text mismatch: expected ‘Make My Expenses your own’, actual ‘{el.text}’"

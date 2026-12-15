import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
     # Use `in` operator for comparison instead of exact match ("==") since we are dealing with UI elements which may have trailing spaces  
    actual = el.text 
    expected = 'My Expenses adapts to your preference:'
    if not (expected in actual):
        raise AssertionError(f"text mismatch: expected '{expected}', but got '{actual}'")

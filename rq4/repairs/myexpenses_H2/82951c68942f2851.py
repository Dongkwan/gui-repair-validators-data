import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
    expected_text = "My Expenses adapts to your preference:"
    actual_text = el.text[:len(expected_text)] # we only compare up to 'preference:' 
    assert actual_text == expected_text, f"text mismatch: expected '{expected_text}', actual '{actual_text}'"

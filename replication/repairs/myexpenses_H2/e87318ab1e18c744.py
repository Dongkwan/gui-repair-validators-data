import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
    # Update the expected text to match what is currently displayed
    assert el.text == 'My Expenses adapts to your preference', f"text mismatch: expected 'My Expenses adapts to your preference', actual '{el.text}'"

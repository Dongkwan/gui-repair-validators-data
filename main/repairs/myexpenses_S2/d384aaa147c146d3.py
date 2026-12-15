import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_onboarding_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
    # Update the expected text to match the current application state
    assert el.text == 'My Expenses adapts to your preference', f"text mismatch: expected 'My Expenses adapts to your preference', actual '{el.text}'"

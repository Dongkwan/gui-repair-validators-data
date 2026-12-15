import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_onboarding_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
    # Updated expected text to match the new UI element's label 
    assert el.text == "My Expenses adapts to your preference", f"text mismatch: expected 'Make My Expenses your own', actual '{el.text}'"

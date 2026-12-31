import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_id(driver):
    # Update the element locator to match the current resource ID from the UI dump
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/themeSpinner')
    assert el.is_displayed()

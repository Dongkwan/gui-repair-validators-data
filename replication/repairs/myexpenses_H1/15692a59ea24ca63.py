import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_id(driver):
    # Update the element ID to match the current UI state
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/themeSpinner')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/themeSpinner')  # Changed the element ID
    assert el.is_displayed()

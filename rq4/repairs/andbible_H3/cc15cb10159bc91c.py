import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_id(driver):
    # Updated resource ID to match current UI element
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/versionText')
    assert el.is_displayed()

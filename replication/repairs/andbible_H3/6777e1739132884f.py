import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_id(driver):
    # Update the resource ID to match a currently visible element on the screen.
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/versionText')
    assert el.is_displayed()

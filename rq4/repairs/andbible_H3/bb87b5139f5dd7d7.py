import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/versionText')
    expected = 'Version 5.1.1117#385a9b424 fdroid standard release (29/08/26 12:55:09)'
    assert el.get_attribute('text') == expected

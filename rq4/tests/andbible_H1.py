import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/importButton')
    assert el.is_displayed()
    assert el.text == 'LOAD DOCUMENT FROM A FILE', f"text mismatch: expected 'LOAD DOCUMENT FROM A FILE', actual '{el.text}'"

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/importButton2')
    assert el.is_displayed()
    assert el.text == 'LOAD DOCUMENTS FROM FILES', f"text mismatch: expected 'LOAD DOCUMENTS FROM FILES', actual '{el.text}'"

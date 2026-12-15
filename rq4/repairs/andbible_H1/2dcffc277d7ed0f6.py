import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/importButton')
    assert el.is_displayed()
    # Update expected text to match the current UI text
    assert el.text == 'LOAD DOCUMENTS FROM FILES', f"text mismatch: expected 'LOAD DOCUMENTS FROM FILES', actual '{el.text}'"

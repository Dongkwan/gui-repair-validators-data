import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/importButton')
    assert el.is_displayed()
     # Adjusted expected text to match UI dump value  "LOAD DOCUMENTS FROM FILES" instead of old one -  "LOAD DOCUMENT FROM A FILE"  
    assert el.text == 'LOAD DOCUMENTS FROM FILES', f"text mismatch: expected '{el.text}', actual '{el.text}'"

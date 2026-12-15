import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_restore_button(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/restoreDatabaseButton')
    assert el.is_displayed()
    # update the expected text to reflect new value from application UI 
    assert el.text ==  'RESTORE DATABASE FILE', f"text mismatch: expected 'RESTORE DATABASE FILE', actual '{el.text}'"

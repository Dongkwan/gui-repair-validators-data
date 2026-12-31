import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_restore_button(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/restoreDatabaseButton')
    assert el.is_displayed()
    assert el.text == '2023-04-01T12:00:00+00:00', f"text mismatch: expected '2023-04-01T12:00:00+00:00', actual '{el.text}'"

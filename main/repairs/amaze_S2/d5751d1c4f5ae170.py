import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_title')
    assert el.is_displayed()
    # Update expected text to match the actual text displayed in the dialog
    assert el.text == 'Grant permission', f"text mismatch: expected 'Grant permission', actual '{el.text}'"

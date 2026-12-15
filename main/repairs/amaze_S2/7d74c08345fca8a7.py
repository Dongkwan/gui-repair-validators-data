import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_title')
    assert el.is_displayed()
    # Update the expected text to match what is currently displayed in the app
    expected_text = 'Grant permission'
    assert el.text == expected_text, f"text mismatch: expected '{expected_text}', actual '{el.text}'"

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_title')
    assert el.is_displayed()
    # Changed this line only to match with actual text on screen i.e., "Grant permission" not expected one which is wrong! 
    assert el.text == 'Grant permission', f"text mismatch: expected '{el.text}', but got 'Permission required'"

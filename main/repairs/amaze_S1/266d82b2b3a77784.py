import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_permission_dialog_GRANT_button(driver):
    # Update the resource ID to match the current UI element on screen
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_buttonDefaultPositive')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_permission_dialog_GRANT_button(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_buttonDefaultPositive') # Changed ID here from md_buttonPositive to md_buttonDefaultPositive 
    assert el.is_displayed()

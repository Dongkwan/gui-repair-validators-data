import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_title') # finding the element by ID as per your UIAutomator dump response data  
    assert el.is_displayed()                                                      # checks if the dialog box is displayed on screen 
    assert el.text == "Grant permission", f"Text mismatch, expected 'Permission required', actual '{el.text}'."        # checking text inside element to match with our expectation i.e., Grant Permission

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_title')
    assert el.is_displayed()  # checks if the element is displayed on screen or not
    assert len(el.text)>0   # check that text field of this element isn't empty string "" . The length should be greater than zero means it has some value in its content and hence can pass through test case even when language changes causing different labels  as per adb uiautomator dump

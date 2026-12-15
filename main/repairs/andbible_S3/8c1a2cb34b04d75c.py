import pytest
from appium.webdriver.common.appiumby import AppiumBy 
    
def test_s3_download_button(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("downloadButton")')   # Changed here
    assert el.is_displayed()

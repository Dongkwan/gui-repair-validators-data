import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_download_button(driver):
    # Update the text in the UiSelector to match the current button text
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("DOWNLOAD DOCUMENTS")')
    assert el.is_displayed()

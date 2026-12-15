import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_download_button(driver):
    # Update the locator strategy to use resource_id instead of text
    el = driver.find_element(AppiumBy.ID, 'downloadButton')
    assert el.is_displayed()

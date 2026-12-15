import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_download_button(driver):
    el = driver.find_element(AppiumBy.XPATH, '//android.widget.Button[@content-desc="DOWNLOAD DOCUMENTS"]')
    assert el.is_displayed()

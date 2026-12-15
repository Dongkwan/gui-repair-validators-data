import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_description(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_description')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    #el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Increase font size")')
    el = driver.find_elements_by_android_uiautomator('new UiSelector().text("Font size")')[0]
    assert el.is_displayed()

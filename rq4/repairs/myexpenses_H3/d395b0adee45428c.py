import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el  = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Font size")') #updated here
    assert el.is_displayed()

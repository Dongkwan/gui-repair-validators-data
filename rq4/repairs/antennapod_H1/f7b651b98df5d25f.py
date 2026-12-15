import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("You are currently not subscribed to any podcasts yet. Tap the menu to add one.")')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("You are not subscribed to any podcasts yet. Open the menu to add a podcast.")')
    assert el.is_displayed() and el.get_attribute('text') == "You are not subscribed to any podcasts yet. Open the menu to add a podcast."

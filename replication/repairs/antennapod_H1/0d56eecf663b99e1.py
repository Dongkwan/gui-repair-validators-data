import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("You are not subscribed").matches(new UiNode(new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().textMatches("Welcome to AntennaPod!")))).click()')
    assert el.is_displayed()

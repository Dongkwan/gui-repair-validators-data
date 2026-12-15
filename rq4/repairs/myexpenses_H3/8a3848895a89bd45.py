import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el  = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("System default")')
    assert "Font size" in el.text # or use any other text that exists on the screen for this element

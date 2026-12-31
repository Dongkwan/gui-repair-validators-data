import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    # Update the selector to match the current text "Font size"
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Font size")')
    assert el.is_displayed()

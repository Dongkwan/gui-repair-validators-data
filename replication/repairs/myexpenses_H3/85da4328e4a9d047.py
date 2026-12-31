import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_font_size_text(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Font size")')
    assert el.is_displayed()

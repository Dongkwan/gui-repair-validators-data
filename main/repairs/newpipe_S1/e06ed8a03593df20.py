import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_button_resource_id(driver):
    search_btn = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().clickable(true).className(\"android.widget.ImageButton\")")
    assert search_btn.is_displayed()
    assert search_btn.is_enabled()

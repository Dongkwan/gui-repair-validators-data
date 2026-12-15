import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_get_started_button(driver):
    btn = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')  # Change ID here to match the actual element id in app interface as per `adb uiautomator dump` output
    assert btn.is_displayed()
    assert btn.is_enabled()

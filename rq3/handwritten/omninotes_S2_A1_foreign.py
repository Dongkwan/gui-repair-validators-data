import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_intro_title(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_title')
    assert el.is_displayed()
    assert el.text == 'com.example.app:id/login_username', f"text mismatch: expected 'com.example.app:id/login_username', actual '{el.text}'"

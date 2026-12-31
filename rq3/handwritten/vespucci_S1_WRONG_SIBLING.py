import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_welcome_message(driver):
    el = driver.find_element(AppiumBy.ID, 'android:id/button1')
    assert el.is_displayed()

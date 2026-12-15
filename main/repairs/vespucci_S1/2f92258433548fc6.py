import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_welcome_message(driver):
    el = driver.find_element(AppiumBy.XPATH, "//*[@text='Welcome']/../following-sibling::android.widget.TextView")
    assert el.is_displayed()

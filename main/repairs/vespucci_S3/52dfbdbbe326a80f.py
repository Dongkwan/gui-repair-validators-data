import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_welcome_dialog_introduction_button(driver):
    el = driver.find_element(AppiumBy.ID, "button3") # or by content-desc and index  etc., if needed
    assert el.is_displayed()

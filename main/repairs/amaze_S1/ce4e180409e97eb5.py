import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_permission_dialog_GRANT_button(driver):
    el = driver.find_element(AppiumBy.ID, 'md_buttonDefaultPositive')
    assert el is not None and el.is_displayed()

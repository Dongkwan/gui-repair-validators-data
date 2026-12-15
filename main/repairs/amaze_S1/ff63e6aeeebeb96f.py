import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_permission_dialog_GRANT_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'md_buttonDefaultPositive') # Changed id here from the original one in your code block
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_permission_dialog_GRANT_button(driver):
    el = driver.find_element(AppiumBy.XPATH, '//android.widget.Button[@text="GRANT"]')
    assert el.is_displayed()

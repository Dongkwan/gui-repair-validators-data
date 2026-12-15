import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_toolbar(driver):  # changed function name for uniqueness, you can revert it if needed!
    el = driver.find_element(AppiumBy.CLASS_NAME, 'android.widget.Toolbar')  
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_toolbar_id(driver):
    el = driver.find_element(AppiumBy.ID, '(element not found — wrong resource-id or selector)')
    assert el.is_displayed()

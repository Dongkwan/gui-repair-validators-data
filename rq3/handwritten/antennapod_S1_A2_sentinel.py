import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    el = driver.find_element(AppiumBy.ID, '(element not found — wrong resource-id or selector)')
    assert el.is_displayed()

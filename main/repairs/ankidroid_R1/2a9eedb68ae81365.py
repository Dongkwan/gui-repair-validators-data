import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_root_layout(driver):
    el = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/root_layout')
    assert el.is_displayed()  # or replace it by other assertions you need to check about this element

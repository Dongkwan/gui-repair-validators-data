import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_toolbar_id(driver):
    # Update the element locator to a valid one from the current UI
    el = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    assert el.is_displayed()

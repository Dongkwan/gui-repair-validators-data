import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_toolbar_search_button(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'action_search')  # Updated accessibility ID
    assert el.is_displayed()

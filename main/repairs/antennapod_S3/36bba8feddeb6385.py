import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_toolbar_search_button(driver):
    # Use the correct accessibility label or resource_id that matches the current UI element
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Search')
    assert el.is_displayed()

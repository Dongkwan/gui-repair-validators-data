import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_toolbar_search_button(driver):
    el  = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Search') # Update accessibility id to match actual content description of Search button in current app version  
    assert el.is_displayed()

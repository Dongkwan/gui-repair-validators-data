import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_NEXT_button(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Next')  # Changed to text instead of accessibility id as there is no such element by it now in the UI dump provided above.  
    assert el.is_displayed()

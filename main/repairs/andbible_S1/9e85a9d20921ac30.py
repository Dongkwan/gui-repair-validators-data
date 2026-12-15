import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_EASY_START_button(driver):
    el = driver.find_elements(AppiumBy.ID, 'easyStartButton')  # Changed here to reflect the new ID if it changes again in future updates or designs of app UI elements
    assert len(el) > 0 , "Element not found"   # Assertion should check for presence instead just checking display state as per your requirement may vary based on how you want this test case. It will fail even when element is hidden but present, use 'is_displayed' only if necessary and make sure it represents what the actual intention of testing

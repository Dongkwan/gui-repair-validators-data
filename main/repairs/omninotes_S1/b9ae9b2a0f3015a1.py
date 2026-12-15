import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_next_button(driver):
    try:  # Try to find by ID first as it's more precise and common way of locating elements in Android UIAutomator2 driver
        el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/next')
    except Exception:  # If element is not found by ID then try to find using content description as a fallback option which might be more accurate for complex UI elements or dynamic ones where the id changes frequently due to updates in app's layout etc.
        el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'next')  # Change this according your actual Content Description of button element on screen
    assert el.is_displayed()

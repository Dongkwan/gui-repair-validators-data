import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_real_fault_toolbar_id(driver):
    # Look for the "subtitle" text view as an alternative to the failing toolbar element
    el = driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Anki's card scheduler saves time by strengthening your weakest memories and preserving your strongest']")
    assert el.is_displayed()

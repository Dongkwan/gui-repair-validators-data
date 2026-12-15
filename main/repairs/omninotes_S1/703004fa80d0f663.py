import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_next_button(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/next')  # Changed from 'it.feio.android.omninotes.foss:id/next_button' to 'it.feio.android.omninotes.foss:id/next'
    assert el.is_displayed()

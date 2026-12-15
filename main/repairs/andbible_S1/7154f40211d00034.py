import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_EASY_START_button(driver):
    # Update the resource_id to match the current UI element
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/easyStartButton')
    assert el.is_displayed()

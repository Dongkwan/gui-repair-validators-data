import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_EASY_START_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/easyStartButton') # updated this line
    assert el.is_displayed()

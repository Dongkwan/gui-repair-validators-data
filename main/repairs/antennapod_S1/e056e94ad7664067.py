import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("de.danoeh.antennapod:id/action_search")')
    assert el.is_displayed()

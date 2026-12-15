import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    el  = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/bottom_navigation_queue') # Change this ID according the actual IDs available now in your app UI elements dump from adb uiautomator dump command execution
    assert el.is_displayed()

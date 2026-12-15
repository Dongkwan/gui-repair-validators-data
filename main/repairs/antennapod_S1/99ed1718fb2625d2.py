import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    el  = driver.find_element(AppiumBy.ID, 'bottom_navigation_queue') # update the id here with actual new one if available in logs provided by adb uiautomator dump command  
    assert el.is_displayed()

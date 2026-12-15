import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    # Update the resource ID to match the current identifier for the Queue tab
    el = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/bottom_navigation_queue')
    assert el.is_displayed()

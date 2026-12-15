import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    # Update the resource_id to match the current identifier in the app.
    el = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/bottom_navigation_queue')
    assert el.is_displayed()

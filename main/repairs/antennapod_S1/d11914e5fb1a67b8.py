import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_bottom_navigation_Queue_tab(driver):
    el  = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/bottom_navigation_queue') # corrected this line here
    assert el.is_displayed()

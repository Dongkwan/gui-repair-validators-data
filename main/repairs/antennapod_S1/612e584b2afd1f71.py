import pytest
from appium import webdriver

def test_s1_bottom_navigation_Queue_tab(driver):
    el = driver.find_element_by_id('de.danoeh.antennapod:id/bottom_navigation_queue')
    assert el.is_displayed()

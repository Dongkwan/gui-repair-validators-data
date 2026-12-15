import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o1_onboarding_Skip_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/fragment_onboarding_skip_button') # updated ID here from cancel to skip button id  
    assert el.is_displayed()

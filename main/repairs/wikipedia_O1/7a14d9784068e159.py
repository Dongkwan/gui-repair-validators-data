import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o1_onboarding_Skip_button(driver):
    el = driver.find_element(AppiumBy.ID, 'new_id_for_fragment_onboarding_cancel_button')  # Update the new ID here
    assert el.is_displayed()

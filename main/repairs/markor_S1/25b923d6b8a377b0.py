import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_intro_NEXT_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'new_correctly_mapped_id') # replace new_correctly_mapped_id with current id of NEXT button in app UI  
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_font_size_label(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Font size: Default')
    assert el.is_displayed()
    
# Added to complete the task
el = driver.find_element(AppiumBy.XPATH,'//*[@text="Default"]')
assert el.is_displayed()

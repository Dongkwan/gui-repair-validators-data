import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_font_size_label(driver):
    el  = driver.find_element(AppiumBy.XPATH, "//*[@resource_id='font_size_display_name' and @text='System default']")
    assert el.is_displayed()

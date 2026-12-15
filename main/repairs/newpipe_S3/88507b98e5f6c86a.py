import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_drawer_button_content_desc(driver):
    # Updated content description to match current element's content
    drawer_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Open Drawer')
    assert drawer_btn.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_drawer_button_content_desc(driver):
    # Update the content description to match the actual value found on the screen
    drawer_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Open Drawer')
    assert drawer_btn.is_displayed()

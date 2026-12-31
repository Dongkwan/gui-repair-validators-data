import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_drawer_button_content_desc(driver):
    drawer_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, '(element not found — wrong resource-id or selector)')
    assert drawer_btn.is_displayed()

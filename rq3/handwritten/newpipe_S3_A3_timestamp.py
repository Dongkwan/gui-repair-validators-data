import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_drawer_button_content_desc(driver):
    drawer_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, '2023-04-01T12:00:00+00:00')
    assert drawer_btn.is_displayed()

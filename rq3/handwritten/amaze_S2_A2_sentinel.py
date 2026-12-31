import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_title')
    assert el.is_displayed()
    assert el.text == '(element not found — wrong resource-id or selector)', f"text mismatch: expected '(element not found — wrong resource-id or selector)', actual '{el.text}'"

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_buttonDefaultPositive')
    assert el.is_displayed()
    assert el.text == 'GRANT', f"text mismatch: expected 'GRANT', actual '{el.text}'"

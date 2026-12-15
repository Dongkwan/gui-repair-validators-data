import pytest
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.common.mobileby import MobileBy

def test_real_fault_toolbar_id(driver):
    el = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/navigation')
    toolbar_el = el.find_element(MobileBy.ANDROID_UIAUTOMATOR, "new UiSelector().resourceId('toolbar')")
    assert toolbar_el.is_displayed()

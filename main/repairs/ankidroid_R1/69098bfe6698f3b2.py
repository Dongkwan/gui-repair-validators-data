import pytest
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.support.ui import WebDriverWait
from appium.webdriver.support import expected_conditions as EC

def wait_for_element(driver, by, timeout=30):
    return WebDriverWait(driver, timeout).until(EC.presence_of_element_located((by,)))

def test_real_fault_toolbar_id(driver):
    wait_for_element(driver, (AppiumBy.ID, 'com.ichi2.anki:id/toolbar'))
    el = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/toolbar')
    assert el.is_displayed()

import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_s1_welcome_message(driver):
    # Wait for element to be available on the page, up to 5 seconds timeout    
    el = WebDriverWait(driver, 5).until(EC.presence_of_element_located((AppiumBy.ID, 'de.blau.android:id/welcome_message')))
    assert el.is_displayed()

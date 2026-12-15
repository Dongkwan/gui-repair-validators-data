import pytest
from appium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    el = driver.find_element(AppiumBy.XPATH, '//android.widget.TextView[@text="Page 1 of 3"]')
    assert el.is_displayed()

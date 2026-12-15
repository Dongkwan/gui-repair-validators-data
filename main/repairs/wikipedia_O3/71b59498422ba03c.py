import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait

def test_o3_onboarding_page_indicator(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Page 2 of 3')
    assert el.is_displayed()

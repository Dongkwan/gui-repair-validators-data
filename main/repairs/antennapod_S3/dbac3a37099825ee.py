import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC

def test_s3_toolbar_search_button(driver):
    wait = WebDriverWait(driver, 10)
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Search podcasts')
    assert el.is_displayed()

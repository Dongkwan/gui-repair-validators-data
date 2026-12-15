import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_toolbar_search_button(driver):
    el = driver.find_element(AppiumBy.XPATH, '//*[contains(@content-desc,"Search podcasts")]')
    assert el.is_displayed()

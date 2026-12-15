import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    # Assuming accessibility id 'Page 1 of 3' does not exist and you want to find element by text instead:
     el = driver.find_element(AppiumBy.XPATH, "//text()[contains(., 'Page 1 of 3')]")  
    assert el.is_displayed()

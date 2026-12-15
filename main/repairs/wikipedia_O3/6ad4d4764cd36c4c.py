import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    # Update this part to search based on a visible element indicating the onboarding status.
    el = driver.find_element(AppiumBy.ID, 'option_label')
    assert '1.\t\tEnglish' in el.text

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o3_onboarding_page_indicator(driver):
    # Update the accessibility ID or use another locator strategy if needed.
    # Here, we assume that "Continue" might be a consistent element on this page.
    el = driver.find_element(AppiumBy.ID, 'fragment_onboarding_forward_button')
    assert el.is_displayed()

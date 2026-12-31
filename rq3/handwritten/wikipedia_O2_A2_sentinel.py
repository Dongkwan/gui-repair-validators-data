import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o2_onboarding_language_button(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLanguageButton')
    assert el.is_displayed()
    assert el.text == '(element not found — wrong resource-id or selector)', f"text mismatch: expected '(element not found — wrong resource-id or selector)', actual '{el.text}'"

import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o2_onboarding_language_button(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLanguageButton')
    assert el.is_displayed()
    assert el.text == '2023-04-01T12:00:00+00:00', f"text mismatch: expected '2023-04-01T12:00:00+00:00', actual '{el.text}'"

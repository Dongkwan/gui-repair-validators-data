import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o2_onboarding_language_button(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLanguageButton')
    assert el.is_displayed()
    assert el.text == '1.\t\tEnglish', f"text mismatch: expected '1.\t\tEnglish', actual '{el.text}'"

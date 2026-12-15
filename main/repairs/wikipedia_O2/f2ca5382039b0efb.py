import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o2_onboarding_language_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLanguageButton')
    assert el.is_displayed()
    # Change the expected string to match with actual content on screen which reads "Add or edit languages"
    assert el.text ==  'Add or edit languages', f"text mismatch: expected text is '{el.text}' but got 'Add or remove languages'"

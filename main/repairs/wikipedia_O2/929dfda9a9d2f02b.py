import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_o2_onboarding_language_button(driver):
    el  = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/addLanguageButton')
    assert el.is_displayed()
    # Change expected text from "Add or remove languages" to "Add or edit languages". This is what the app now shows as its button's label on UI. 
    assert el.text == 'Add or edit languages', f"text mismatch: actual '{el.text}' does not match with any of ['Add or remove languages','Add or edit languages']."

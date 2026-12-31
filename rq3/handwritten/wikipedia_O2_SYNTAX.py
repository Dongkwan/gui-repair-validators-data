import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_o2_onboarding_language_button(driver):
    el = driver.find_element(AppiumBy.ID, "org.wikipedia.alpha:id/addLanguageButton")
    assert el.is_displayed()
    assert el.text == "Add or edit languages", (
        f"text mismatch: expected 'Add or edit languages', actual '{el.text}'"
    )

)(

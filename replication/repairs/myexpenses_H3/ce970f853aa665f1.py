import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    # Update the locator strategy to match the current text "System default"
    el = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Font size")'
    )
    assert el.is_displayed()

    # Additional check for the expected text under the "Font size" element
    font_size_text_el = el.get_next_sibling()
    expected_text = "System default"
    actual_text = font_size_text_el.text
    assert actual_text == expected_text, f"Expected '{expected_text}', but got '{actual_text}'"

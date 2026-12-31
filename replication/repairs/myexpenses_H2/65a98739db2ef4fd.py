import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h2_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
    actual_text = el.text.strip()  # remove leading and trailing spaces
    expected_text = 'My Expenses adapts to your preference:'
    if actual_text == expected_text:
        print("Test passed")
    else:
        raise AssertionError(f"text mismatch: expected '{expected_text}', actual '{actual_text}'")

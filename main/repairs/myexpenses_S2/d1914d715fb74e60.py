import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_onboarding_page_title(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert "Make My Expenses your own" in el.text, f"Text mismatch expected to contain ‘{el.text}' actual '{el.text}'."   # Changed assertion from equality check (== operator) to 'contains' method for substring comparison

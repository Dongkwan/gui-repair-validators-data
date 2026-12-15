import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_onboarding_Next_button(driver):
    # Update the resource ID to match the current UI element on the screen
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_navbar_next')
    assert el.is_displayed()

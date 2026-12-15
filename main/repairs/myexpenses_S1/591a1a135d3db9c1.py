import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s1_onboarding_Next_button(driver):
    el = driver.find_element(AppiumBy.ID, 'suw_navbar_next') # changed from 'org.totschnig.myexpenses:id/suw_button_next' to 'suw_navbar_next'
    assert el.is_displayed()

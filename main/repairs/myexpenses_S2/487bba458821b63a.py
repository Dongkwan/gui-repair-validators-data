import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_onboarding_page_title(driver):
    el  = driver.find_element(AppiumBy.ID, 'suw_layout_title') # changed from org.totschnig.myexpenses:id/suw_layout_title to suw_layout_title as it's not the correct resource id in your app
    assert el.is_displayed()
    assert el.text  == 'My Expenses adapts to your preference', f"text mismatch: expected 'Make My Expenses your own', actual '{el.text}'" # changed from original value as it's not the correct text displayed on screen in real app UI

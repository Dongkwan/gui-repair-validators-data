import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    # Check text view with resource id 'font_size_display_name' which is displaying "Font size" in your case 
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("font_size_display_name")')
     # Instead of asserting text directly we are checking if the element is displayed or not as per your test case requirement 
    assert el.is_displayed()

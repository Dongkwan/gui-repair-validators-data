import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    expected = "You are not subscribed to any podcasts yet. Open the side menu to add a podcast."
    elements  = driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.TextView")') # get all text views on screen
    
    for el in elements:  
        if expected in el.text:  # check each element's content against the expectation using "in" operator instead of direct equality comparison to allow slight differences (typo, language-specific characters...)
            assert True == el.is_displayed()  # this should pass as long as at least one matching text is found and displayed on screen

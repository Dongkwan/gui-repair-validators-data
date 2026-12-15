import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.action_chains import ActionChains

def test_h1_historical_text(driver):
    # locate the More options menu item using content description instead of text attribute 
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().contentDescription("More options")')
    
    ActionChains(driver).move_to_element(el).click(el).perform() # click on it to open the side menu if necessary

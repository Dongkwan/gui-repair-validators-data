import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_font_size_label(driver):
    # Using 'text1' as it is a resource id that appears in UI hierarchy, but actual text might differ based on app language or settings 
    el = driver.find_element(AppiumBy.ID, "text1")  
    assert el.is_displayed() and not el.get_attribute('clickable') # if it is clickable then its a label otherwise an option to choose font size

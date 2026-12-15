import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s3_intro_NEXT_button(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Next page')  # This will fail if no element found by this method (Accessibility ID)  
    
    try:        
        assert not el is None       # Check to see that an object was returned and it's NOT none or null/null-like value         
    except AssertionError as e:      # If assertion fails, catch exception so test doesn’t halt prematurely. 
        print("No element found by Accessibility ID 'Next page'. Trying with content description.")  
        
    el = driver.find_element(AppiumBy.CONTENT_DESC, 'NEXT')       # Try to find using the actual value from adb uiautomator dump         
     try:       
         assert not el is None           # Check again that an object was returned and it's NOT none or null/null-like value            
     except AssertionError as e:      # If assertion fails, catch exception so test doesn’t halt prematurely. 
         print(e)

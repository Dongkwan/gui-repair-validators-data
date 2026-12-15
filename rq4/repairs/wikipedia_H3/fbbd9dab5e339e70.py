import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h3_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/primaryTextView')
     # Check if the element is displayed on screen 
    assert el.is_displayed()
  
    actualText=el.text.replace("…", "...")# replace unicode ellipsis with regular ellipses for comparison to work properly in Python, as it might not recognize Unicode characters while comparing strings directly using == operator    
    expectedText='The Free Encyclopedia\n...in over 300 languages' # update this string based on actual UI content. I assumed the rest of your text is same just 'nearly' changed into 'over'. If you want to verify complete texts, please provide full list here for comparison
   assert actualText == expectedText

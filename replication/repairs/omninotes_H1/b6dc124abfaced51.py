import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el  = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_description')
    
    # Use .strip() to remove leading and trailing spaces along with '\n' characters from the text retrieved by Appium
    assert el.is_displayed()
    expected =  "Thanks for using Omni Notes \n\n The opensource alternative \n for productivity and \n leisure note-taking \n\n Press \"Proceed\" to end tour \n and start inserting your first note!"
     # Use .strip() here as well while comparing the text, this will ensure we are not matching due differences in newlines or spaces. 
    assert el.text.strip() == expected.strip()

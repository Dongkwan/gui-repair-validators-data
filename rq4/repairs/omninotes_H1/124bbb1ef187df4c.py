import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_description')
    assert el.get_attribute('text').strip() == 'Thanks for using Omni Notes \nThe opensource alternative for productivity and leisure note-taking!'

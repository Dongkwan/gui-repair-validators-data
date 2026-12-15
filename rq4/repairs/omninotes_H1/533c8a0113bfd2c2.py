import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_description')
    assert el.is_displayed()
    expected_text = 'Thanks for using Omni Notes \n\n The opensource alternative \n for productivity and \n leisure note-taking!'
    assert el.text == expected_text

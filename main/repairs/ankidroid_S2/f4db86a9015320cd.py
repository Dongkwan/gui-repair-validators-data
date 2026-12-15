import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_get_started_button_text(driver):
    btn = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    assert btn.is_displayed()
    assert btn.text == 'Get Started', f"Start button text error: Expected='Get Started', Actual='{btn.text}'"

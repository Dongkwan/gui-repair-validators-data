import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_home_screen_welcome_title(driver):
    el = driver.find_element(AppiumBy.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
    assert el.text == '(element not found — wrong resource-id or selector)', f"text mismatch: expected '(element not found — wrong resource-id or selector)', actual '{el.text}'"

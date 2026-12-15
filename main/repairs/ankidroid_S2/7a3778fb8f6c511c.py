import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_get_started_button_text(driver):
    btn  = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    assert btn.is_displayed()
    # Updated the expected text value from "Begin" to "Get Started"
    assert btn.text == 'Get Started', f"시작 버튼 텍스트 오류: 예상='Get Started', 실제='{btn.text}'"

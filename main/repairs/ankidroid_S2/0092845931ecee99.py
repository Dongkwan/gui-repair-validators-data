import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_get_started_button_text(driver):
    btn = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    assert btn.is_displayed()
    assert btn.text == "Sync from AnkiWeb", f"시작 버튼 텍스트 오류: 예상='Sync from AnkiWeb', 실제='{btn.text}'"

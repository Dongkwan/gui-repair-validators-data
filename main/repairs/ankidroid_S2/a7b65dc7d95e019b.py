import pytest
from appium.webdriver.common.appiumby import AppiumBy

@pytest.mark.parametrize("button_text", ['Get Started']) # add other button texts if there are more buttons with same text 
def test_get_started_button_texts(driver, button_text):
    btn = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')   # find the element based on ID
    assert btn.is_displayed()  # check if it's displayed
    assert btn.text == button_text , f"시작 버튼 텍스트 오류: 예상='{button_text}', 실제='{btn.text}'"   # check if the text matches our expected value

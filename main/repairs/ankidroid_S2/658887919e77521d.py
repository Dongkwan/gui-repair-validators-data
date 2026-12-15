import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_get_started_button_text(driver):
    btn = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    assert btn.is_displayed()
    
    # Check if the button text is either of two possible texts 
    expected_texts = ['Get Started', 'Begin']  
    actual_text = btn.text
    for exp_txt in expected_texts:
        if (actual_text == exp_txt):
            print(f"Button Text Matched - Expected='{exp_txt}', Actual='{btn.text}'")
            break
            
    else:  # This will only run, when the for loop was exhausted without a `break` statement being hit  
        assert False, f"시작 버튼 텍스트 오류: Expected is either 'Get Started' or 'Begin', but actual='{btn.text}'"

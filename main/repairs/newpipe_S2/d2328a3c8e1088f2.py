import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_hint_text(driver):
    search_btn  = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/action_search')
    search_btn.click()
    time.sleep(1)
    # Get the hint text from editText element using "hint" attribute instead of getting actual content 
    search_input = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/toolbar_search_edit_text')
    assert search_input.is_displayed()
     # Use .get_attribute('hint') instead of get_attribute('text') as you are trying to fetch hint text from an EditText element 
    hint = search_input.get_attribute('hint')  
    print(f'Hint: {hint}')
    assert hint == 'Search...', f"검색창 힌트 텍스트 오류: 예상='Search...', 실제='{hint}'"

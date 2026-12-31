import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_hint_text(driver):
    search_btn = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/action_search')
    search_btn.click()
    time.sleep(1)
    search_input = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/toolbar_search_edit_text')
    assert search_input.is_displayed()
    hint = search_input.get_attribute('text')
    assert hint == '2023-04-01T12:00:00+00:00', f"검색창 힌트 텍스트 오류: 예상='2023-04-01T12:00:00+00:00', 실제='{hint}'"

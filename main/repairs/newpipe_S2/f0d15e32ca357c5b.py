import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_search_hint_text(driver):
    search_btn = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/action_search')
    search_btn.click()
    time.sleep(1)
    search_input = driver.find_element(AppiumBy.ID, 'org.schabi.newpipe:id/toolbar_search_edit_text')
    assert search_input.is_displayed(), f"Search input is not displayed."
    hint = search_input.get_attribute('text')
    assert hint == 'Search YouTube', f"Search hint text error. Expected='Search YouTube', Actual='{hint}'"

import time
from selenium import webdriver
import pytest

class TestSearchHintText():
    def test_search_hint_text(self):
        self.driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_capabilities={'platformName': 'android', 'deviceName': 'emulator-5554', 'appPackage': 'org.schabi.newpipe', 'appActivity': '.ui.MainActivity'})
        self.driver.implicitly_wait(10)
        search_btn = self.driver.find_element_by_id('org.schabi.newpipe:id/action_search')
        search_btn.click()
        time.sleep(2)
        search_input = self.driver.find_element_by_id('org.schabi.newpipe:id/toolbar_search_edit_text')
        hint = search_input.get_attribute("text")
        assert hint == "Search...", f"검색창 힌트 텍스트 오류: 예상='Search...', 실제='{hint}'"

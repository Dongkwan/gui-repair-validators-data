import pytest
from appium import webdriver
from selenium.webdriver.support import expected_conditions as EC

def test_s3_intro_NEXT_button(driver):
    el = driver.find_element_by_accessibility_id("next")
    assert el.is_displayed()

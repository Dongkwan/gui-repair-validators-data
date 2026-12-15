import pytest
from appium import webdriver
from appium.webdriver.common.by import By

def test_s2_intro_page_title(driver):
    el = driver.find_element(By.ID, 'net.gsantner.markor:id/title')
    assert el.is_displayed()
    assert el.text == 'Main View', f"text mismatch: expected 'Main Screen', actual '{el.text}'"

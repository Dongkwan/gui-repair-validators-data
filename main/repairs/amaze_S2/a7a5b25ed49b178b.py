import pytest
from appium import webdriver
from selenium.webdriver.common.by import By

def setup_function(function):
    desired_caps = {}
    desired_caps['platformName'] = 'Android'
    desired_caps['deviceName'] = 'Pixel_2_API_30'
    desired_caps['appPackage'] = 'com.amaze.filemanager'
    desired_caps['appActivity'] = '.activities.MainActivityAmaze'

    global driver
    driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)

def teardown_function(function):
    driver.quit()

def test_s2_permission_dialog_title():
    el = driver.find_element(By.ID, 'com.amaze.filemanager:id/md_buttonDefaultPositive')
    assert el.is_displayed()
    assert el.text == 'GRANT', f"text mismatch: expected 'Grant', actual '{el.text}'"

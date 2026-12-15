import pytest
from appium import webdriver
import time
desired_caps = {}
desired_caps['platformName'] = 'Android'
desired_caps['deviceName'] = 'Pixel_API_30'
desired_caps['appPackage'] = 'net.gsantner.markor'
desired_caps['appActivity'] = '.activity.DocumentActivity'
desired_caps['automationName'] = 'uiautomator2'
driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
time.sleep(5) #let app load
def test_s3_intro_NEXT_button(self):
    el = driver.find_element_by_id("next")
    assert el.is_displayed()
    time.sleep(2) #pause before clicking
    el.click()

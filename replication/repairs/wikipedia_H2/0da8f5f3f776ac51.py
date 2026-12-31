import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

def before_all():
    caps = {'platformName': 'android',
            'deviceName': 'Pixel 2 XL API 30',
            'autoLaunch': True,
            'package': 'org.wikipedia.alpha'}
    global driver
    driver = webdriver.Remote('http://localhost:4723/wd/hub', caps)

def after_all():
    driver.quit()

before_all()

def test_h2_historical_id(driver):
    el = driver.find_element(AppiumBy.ID, 'addLanguageButton')
    assert el.is_displayed()

after_all()

import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

def setup_function(function):
    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', caps)
    function.driver = driver
    
caps = {}
caps["deviceName"] = "Android"
caps["automationName"] = "uiautomator2"
caps['appPackage'] = 'it.feio.android.omninotes.foss'
caps['appActivity'] = '.activities.SplashScreenActivity'
# caps['noReset'] = True # comment out this line to run app from scratch for every test
caps["newCommandTimeout"] = "30"

def teardown_function(function):
    function.driver.quit()
    
class TestOmniNotes:
    def test_s1_intro_next_button(self, driver):
        el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/next')
        assert el.is_displayed()

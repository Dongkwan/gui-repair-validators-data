from selenium.webdriver import Remote # need this to create a driver object
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
import pytest
import time

@pytest.fixture(scope="module")
def driver():
    desired_caps = {
        'platformName': 'Android',
        # add other caps as needed
        'automationName': 'UiAutomator2'
    }
    driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
    yield driver
    driver.quit()

def test_o1_onboarding_Skip_button(driver):
    el = driver.find_element(AppiumBy.ID, 'fragment_onboarding_skip_button')
    assert el.is_displayed()

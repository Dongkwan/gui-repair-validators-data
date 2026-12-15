import pytest
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.mobileby import MobileBy

@pytest.fixture(scope="function")
def setup():
    desired_caps = {}
    global driver
    driver = webdriver.Remote("http://localhost:4723/wd/hub", desired_caps)
    return driver


def test_s3_welcome_dialog_introduction_button(setup):
    el1 = WebDriverWait(driver, 20).until(EC.presence_of_element_located((MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("READ THE INTRODUCTION")')))
    assert el1.is_displayed()

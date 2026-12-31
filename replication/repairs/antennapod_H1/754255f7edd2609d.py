import pytest
from appium import webdriver

@pytest.fixture()
def driver():
    caps = {
        "platformName": "Android",
        "deviceName": "Android Emulator",
        "appPackage": "de.danoeh.antennapod",
        "appActivity": ".MainActivity"
    }
    return webdriver.Remote(
        command_executor="http://127.0.0.1:4723/wd/hub",
        desired_capabilities=caps)

def test_h1_historical_text(driver):
    el = driver.find_element_by_xpath("//*[@resource-id='titleLabel']")
    assert el.is_displayed()

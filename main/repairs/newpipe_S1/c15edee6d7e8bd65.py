import pytest
from appium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

@pytest.fixture(scope='module')
def driver():
    desired_caps = {
        'app': 'org.schabi.newpipe',
        # other caps are removed for brevity
        'deviceName': "Pixel 3 XL",
        'platformName': 'Android'
    }
    
    global driver
    driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
    yield driver
    driver.quit()

def test_search_button_resource_id(driver):
    wait = WebDriverWait(driver, 10)
    
    search_btn = wait.until(EC.element_to_be_clickable((By.ID, 'org.schabi.newpipe:id/action_search')))
    assert search_btn.is_displayed()
    assert search_btn.is_enabled()

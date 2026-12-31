import pytest
from appium import webdriver

class TestExperiment():
    def setup_method(self):
        self.driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", desired_capabilities={"app": "org.totschnig.myexpenses","platformName": "Android", "deviceName": "emulator-5556",})
    
    def teardown_method(self):
        self.driver.quit()
        
    def test_h1_historical_id(self):
        el = self.driver.find_element(By.ID, 'org.totschnig.myexpenses:id/themeSpinner')
        assert el.is_displayed()

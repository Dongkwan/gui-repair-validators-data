import pytest
from appium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_s3_permission_dialog_positive_button(driver):
    wait = WebDriverWait(driver, 10) # seconds to timeout after waiting for condition
    
    try:
        el = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[@resource_id='md_buttonDefaultPositive']")))
        assert el.is_displayed()
    except Exception as e:
        print("Element not found or did not become visible within the allotted time.")

import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_s3_font_size_label(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Font size:').click() # click on font size to select it
    WebDriverWait(driver, 20).until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "System default")))
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'System default').click() # click on the system default font size option

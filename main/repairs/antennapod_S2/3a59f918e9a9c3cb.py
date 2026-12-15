import pytest
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

def test_s2_home_screen_welcome_title(driver):
    el = driver.find_element(By.ID, 'de.danoeh.antennapod:id/titleLabel')
    assert el.is_displayed()
    assert el.text == 'Welcome to Antenna Pod!'

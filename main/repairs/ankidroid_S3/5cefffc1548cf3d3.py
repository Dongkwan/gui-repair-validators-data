import time
import pytest
from appium import webdriver
from selenium.webdriver.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_for_element(driver, xpath, timeout=10):
    try:
        element = WebDriverWait(driver, timeout).until(EC.presence_of_element_located((AppiumBy.XPATH, xpath)))
        return element
    except TimeoutException:
        print(f"Timed out waiting for element with XPath {xpath}")
        return None

def test_create_deck_fab_content_desc(driver):
    get_started = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    get_started.click()
    time.sleep(1)
    try:
        cont = wait_for_element(driver, '//*[@text="Continue"]')
        cont.click()
        time.sleep(2)
    except TimeoutException:
        pass

    fab = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/fab_main')
    fab.click()
    time.sleep(1)

    create_deck = wait_for_element(driver, '//*[@text="Create new deck"]')
    assert create_deck is not None and create_deck.is_displayed()

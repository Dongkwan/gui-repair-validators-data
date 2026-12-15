import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_create_deck_fab_content_desc(driver):
    get_started = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    get_started.click()

    # Wait until the continue button is clickable and then click it.
    cont = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((AppiumBy.ID, 'com.ichi2.anki:id/continue_button'))
    )
    cont.click()

    fab = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/fab_main')
    fab.click()

    # Wait until the "Create deck" element is displayed and then assert it.
    create_deck = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, 'Create deck'))
    )
    assert create_deck.is_displayed()

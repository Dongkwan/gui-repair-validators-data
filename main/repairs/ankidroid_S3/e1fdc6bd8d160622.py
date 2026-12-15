import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_create_deck_fab_content_desc(driver):
    get_started = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    get_started.click()
    time.sleep(1)
    try:
        cont = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/continue_button')
        cont.click()
        time.sleep(2)
    except Exception:
        pass
    fab = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/fab_main')
    fab.click()
    time.sleep(1)
    create_deck = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Create deck') # Changed from "Create new deck" to "Create deck"
    assert create_deck.is_displayed()

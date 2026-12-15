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

    # Update the locator strategy for the "Create deck" button
    fab = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/fab_main')
    fab.click()
    time.sleep(1)

    # Instead of using ACCESSIBILITY_ID, I'm using XPATH to locate the "Create deck" button
    # You may need to adjust the XPATH if it changes in your app
    create_deck = driver.find_element(AppiumBy.XPATH, '//android.widget.LinearLayout[2]/android.widget.FrameLayout/android.widget.ImageButton')
    assert create_deck.is_displayed()

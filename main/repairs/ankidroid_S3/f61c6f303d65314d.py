def test_create_deck_fab_content_desc(driver):
    get_started  = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/get_started')
    get_started.click()
    time.sleep(1)
    try:
        cont  = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/continue_button')
        cont.click()
        time.sleep(2)
    except Exception:
        pass
    fab  = driver.find_element(AppiumBy.ID, 'com.ichi2.anki:id/fab_main')
    fab.click()
    time.sleep(1)
     # Assuming the text is unique and not changed across different languages or configurations of app
    create_deck  = driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Create deck']")  
    assert create_deck.is_displayed()

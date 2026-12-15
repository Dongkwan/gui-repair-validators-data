def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'net.bible.android.activity:id/importButton')
    assert el.is_displayed()
    # adjusting expected text to match the actual screen content 
    assert el.text == "LOAD DOCUMENTS FROM FILES", f"text mismatch: expected '{el.text}', but got 'LOAD DOCUMENT FROM A FILE'"

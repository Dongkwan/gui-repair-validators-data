def test_h2_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.totschnig.myexpenses:id/suw_layout_title')
    assert el.is_displayed()
     # remove colon from expected text 
    assert el.text == "My Expenses adapts to your preference", f"text mismatch: {el.text}"

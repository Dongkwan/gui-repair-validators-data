def test_h3_historical_text(driver):
    el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/primaryTextView')
    assert el.is_displayed()
     # Assuming the text is always starting with "The Free Encyclopedia\n..." 
    expected_prefix = "The Free Encyclopedia\n…in over"  
    actual_text=el.text[:len(expected_prefix)]  # get only common parts of strings for comparison     
    assert actual_text == expected_prefix, f'Actual text "{actual_text}" does not match the expectation.'

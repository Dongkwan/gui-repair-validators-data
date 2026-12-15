def test_s2_intro_title(driver):
    el = driver.find_element(AppiumBy.ID, 'it.feio.android.omninotes.foss:id/intro_title')
    
    # Get the text and strip any leading or trailing whitespace characters as well new lines 
    actual_text = el.text.strip()
    expected_text = "Welcome to OmniNotes!"
    
    assert actual_text == expected_text, f"text mismatch: expected '{expected_text}', actual '{actual_text}'"

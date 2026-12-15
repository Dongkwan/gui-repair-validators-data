def test_s3_toolbar_search_button(driver):
    el  = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'Search') # Changed here from your original string to actual content desc value  
    assert el.is_displayed()

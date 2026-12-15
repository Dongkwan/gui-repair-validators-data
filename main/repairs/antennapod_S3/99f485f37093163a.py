def test_s3_toolbar_search_button(driver):
    el = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'action_search')  # replace here the ID with existing one from UI elements dump output
    assert el.is_displayed()

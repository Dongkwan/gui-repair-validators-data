def test_s1_welcome_message(driver):
    el = driver.find_element(AppiumBy.ID, 'welcome_message') # Changed ID here
    assert el.is_displayed()

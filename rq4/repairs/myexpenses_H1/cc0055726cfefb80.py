def test_h1_historical_id(driver):
    el  = driver.find_element(AppiumBy.ID, 'suw_layout_title') # replace with valid ID from adb uiautomator dump  
    assert el.is_displayed()

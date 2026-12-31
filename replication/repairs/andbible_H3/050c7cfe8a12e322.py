def test_h3_historical_id(driver):
    el = driver.find_element(AppiumBy.XPATH, '//text()[contains(.,"There are currently no Bibles installed")]')   # replace this with actual xpath to your element if it's different 
    assert el.is_displayed()

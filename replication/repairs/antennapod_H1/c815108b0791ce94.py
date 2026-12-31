def test_h1_historical_text(driver):
    el = driver.find_element(AppiumBy.XPATH, '//*[@text="You are not subscribed to any podcasts yet. Open the menu to add a podcast."]')
    assert el.is_displayed()

el = driver.find_element(AppiumBy.ID, 'org.wikipedia.alpha:id/fragment_onboarding_skip_button')
assert el.is_displayed()

def test_o3_onboarding_page_indicator(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 
                             'new UiSelector().text("Page 1 of 3")') # Update with appropriate locator if needed
    assert el.is_displayed() and el.is_enabled(), "Element not found or disabled"

def test_s3_welcome_dialog_introduction_button(driver):
    el = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("READ THE INTRODUCTION")')  # change the expected text here to match your app's actual content at runtime  
    assert el.is_displayed()

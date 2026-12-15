from appium.webdriver.common.by import By

def test_s3_intro_NEXT_button(driver):
    el = driver.find_element(By.XPATH, '//android.view.View[@content-desc="NEXT"]')
    assert el is not None

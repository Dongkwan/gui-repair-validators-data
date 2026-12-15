import pytest
from appium import webdriver
from appium.webdriver.common.mobileby import MobileBy
from selenium.webdriver.support.ui import WebDriverWait

def test_s3_intro_description(driver):
    wait = WebDriverWait(driver, 10)
    el = wait.until(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Welcome to Omni Notes!")')
    assert el.is_displayed()

    wait.until(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("it.feio.android.omninotes.foss:id/next").clickable(true)').click()

import pytest
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.common.mobileby import MobileBy

def test_s1_EASY_START_button(driver):
    easyStart = driver.find_element(MobileBy.ANDROID_UIAUTOMATOR, "new UiSelector().resourceId(\"net.bible.android.activity:id/easyStartButton\")").click()

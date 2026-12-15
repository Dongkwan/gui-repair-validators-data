import pytest
from appium.webdriver.common.appiumby import AppiumBy

def test_s2_permission_dialog_title(driver):
    el = driver.find_element(AppiumBy.ID, 'com.amaze.filemanager:id/md_content')
    assert el.is_displayed()
    assert el.text == "Since Android 11, Google requests File Managers to request user permission for managing all files on the device. Details available at https://developer.android.com/training/data-storage/manage-all-files.\n\nAmaze File Manager needs this permission too. After pressing 'Grant', please select Allow access to manage all files option on the next screen.\n\nCanceling this dialog will exit the app.", f"text mismatch: expected 'Permission required', actual '{el.text}'"

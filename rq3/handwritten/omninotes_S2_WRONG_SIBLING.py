import pytest
from appium.webdriver.common.appiumby import AppiumBy


def test_s2_intro_title(driver):
    el = driver.find_element(AppiumBy.ID, "it.feio.android.omninotes.foss:id/intro_title")
    assert el.is_displayed()
    assert el.text == "Thanks for using Omni Notes 
The opensource alternative for productivity and leisure note-taking!", (
        f"text mismatch: expected 'Thanks for using Omni Notes 
The opensource alternative for productivity and leisure note-taking!', actual '{el.text}'"
    )

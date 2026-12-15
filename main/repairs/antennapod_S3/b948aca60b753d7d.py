def test_search_button(driver):
    # Locate the "More options" menu item first since it should always be present. 
    moreOptions = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'More options')
    
    if el.is_displayed():
        print("Menu is displayed")
    else:
        raise Exception('"{}" not found'.format('Search podcasts'))

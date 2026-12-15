btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, 'get_started') # if content_desc is "Get Started" button here  
assert btn.text == 'Begin', f"시작 버튼 텍스트 오류: 예상='Begin', 실제='{btn.text}'"    # or interact with button and then get the text

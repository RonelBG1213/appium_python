from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import AndroidBasePage


class AndroidLoginPage(AndroidBasePage):
    USERNAME_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    ERROR_MESSAGE = (AppiumBy.ACCESSIBILITY_ID, "test-Error message")
    ERROR_MESSAGE_TEXT = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-Error message']//android.widget.TextView")
    
    def enter_username(self, username):
        self.send_keys(*self.USERNAME_FIELD, username)
    
    def enter_password(self, password):
        self.send_keys(*self.PASSWORD_FIELD, password)
    
    def click_login(self):
        self.click(*self.LOGIN_BUTTON)
    
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    
    def get_error_message(self):
        """Get error message text with multiple fallback methods"""
        try:
            # First try to get text from TextView child element
            try:
                element = self.find_element(*self.ERROR_MESSAGE_TEXT)
                text = element.text
                if text and text.strip():
                    return text.strip()
            except:
                pass
            
            # Fallback to the parent element
            element = self.find_element(*self.ERROR_MESSAGE)
            
            # Try different ways to get the text
            text = element.text
            if text and text.strip():
                return text.strip()
            
            # For Android, try getting all child elements with text
            try:
                from appium.webdriver.common.appiumby import AppiumBy
                children = element.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
                for child in children:
                    child_text = child.text
                    if child_text and child_text.strip() and "test-" not in child_text:
                        return child_text.strip()
            except:
                pass
            
            # Try getting the attribute
            for attr in ['text', 'value', 'label']:
                try:
                    attr_text = element.get_attribute(attr)
                    if attr_text and attr_text.strip() and "test-" not in attr_text:
                        return attr_text.strip()
                except:
                    pass
            
            return ""
        except Exception as e:
            from utils.logger import TestLogger
            TestLogger.warning(f"Could not get error message: {str(e)}")
            return ""
    
    def is_error_displayed(self):
        """Check if error message is displayed with wait"""
        import time
        time.sleep(1)  # Brief wait for error to appear
        return self.is_displayed(*self.ERROR_MESSAGE)
    
    def is_username_field_displayed(self):
        return self.is_displayed(*self.USERNAME_FIELD)

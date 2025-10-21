from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import AndroidBasePage


class AndroidMenuPage(AndroidBasePage):
    LOGOUT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    
    def click_logout(self):
        self.click(*self.LOGOUT_BUTTON)
    
    def is_logout_button_displayed(self):
        return self.is_displayed(*self.LOGOUT_BUTTON)

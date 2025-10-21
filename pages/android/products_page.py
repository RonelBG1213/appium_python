from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import AndroidBasePage


class AndroidProductsPage(AndroidBasePage):
    PRODUCTS_TITLE = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    CART_BADGE = (AppiumBy.ACCESSIBILITY_ID, "test-Cart badge")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    
    def is_products_page_displayed(self):
        return self.is_displayed(*self.PRODUCTS_TITLE)
    
    def get_products_title(self):
        return self.get_text(*self.PRODUCTS_TITLE)
    
    def get_product_items(self):
        return self.find_elements(AppiumBy.CLASS_NAME, "android.view.ViewGroup")
    
    def add_first_product_to_cart(self):
        self.click(*self.ADD_TO_CART_BUTTON)
    
    def is_cart_badge_displayed(self):
        return self.is_displayed(*self.CART_BADGE)
    
    def open_menu(self):
        self.click(*self.MENU_BUTTON)

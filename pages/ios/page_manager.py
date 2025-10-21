from functools import cached_property
from pages.ios.login_page import iOSLoginPage
from pages.ios.products_page import iOSProductsPage
from pages.ios.menu_page import iOSMenuPage

class iOSPageManager:
    def __init__(self, driver):
        self.driver = driver

    @cached_property
    def login_page(self):
        return iOSLoginPage(self.driver)

    @cached_property
    def products_page(self):
        return iOSProductsPage(self.driver)

    @cached_property
    def menu_page(self):
        return iOSMenuPage(self.driver)

from functools import cached_property
from pages.android.login_page import AndroidLoginPage
from pages.android.products_page import AndroidProductsPage
from pages.android.menu_page import AndroidMenuPage

class AndroidPageManager:
    def __init__(self, driver):
        self.driver = driver

    @cached_property
    def login_page(self):
        return AndroidLoginPage(self.driver)

    @cached_property
    def products_page(self):
        return AndroidProductsPage(self.driver)

    @cached_property
    def menu_page(self):
        return AndroidMenuPage(self.driver)

import pytest
from utils.logger import TestLogger


class TestLogin:
    
    def test_successful_login(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to login screen")
        take_screenshot("01_login_screen")
        
        TestLogger.step("Enter valid username and password")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Click login button")
        take_screenshot("02_after_login")
        
        TestLogger.step("Verify products page is displayed")
        assert pages.products_page.is_products_page_displayed(), "Products page not displayed"
        
        TestLogger.step("Login successful - Products page verified")
        take_screenshot("03_products_page_verified")
    
    def test_locked_user_login(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to login screen")
        take_screenshot("01_login_screen")
        
        TestLogger.step("Enter locked user credentials")
        pages.login_page.login(
            test_data["invalid_users"]["locked_user"]["username"],
            test_data["invalid_users"]["locked_user"]["password"]
        )
        
        TestLogger.step("Attempt to login with locked user")
        take_screenshot("02_login_attempted")
        
        TestLogger.step("Verify error message is displayed")
        assert pages.login_page.is_error_displayed(), "Error message not displayed"
        error_text = pages.login_page.get_error_message()
        
        TestLogger.step(f"Validate error message content: {error_text}")
        assert "locked out" in error_text.lower(), f"Unexpected error: {error_text}"
        
        TestLogger.step("Error message verified successfully")
        take_screenshot("03_error_message_verified")


class TestProductCatalog:
    
    def test_product_list_display(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to login screen")
        take_screenshot("01_login_screen")
        
        TestLogger.step("Login with valid credentials")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Wait for products page to load")
        take_screenshot("02_logged_in")
        
        TestLogger.step("Get product list")
        products = pages.products_page.get_product_items()
        
        TestLogger.step(f"Verify products are displayed (Found: {len(products)} products)")
        assert len(products) > 0, "No products found"
        
        TestLogger.step("Product list verification successful")
        take_screenshot("03_products_displayed")
    
    def test_add_product_to_cart(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to login screen")
        take_screenshot("01_login_screen")
        
        TestLogger.step("Login with valid credentials")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Navigate to products page")
        take_screenshot("02_products_page")
        
        TestLogger.step("Add first product to cart")
        pages.products_page.add_first_product_to_cart()
        
        TestLogger.step("Capture state after adding product")
        take_screenshot("03_product_added")
        
        try:
            TestLogger.step("Verify cart badge is displayed")
            assert pages.products_page.is_cart_badge_displayed(), "Cart badge not displayed"
            TestLogger.step("Cart badge verified successfully")
            take_screenshot("04_cart_badge_verified")
        except Exception as e:
            TestLogger.step(f"Cart badge check failed: {str(e)}", level="ERROR")
            take_screenshot("04_cart_badge_check_failed")
            raise


class TestMenuNavigation:
    
    def test_logout(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to login screen")
        take_screenshot("01_login_screen")
        
        TestLogger.step("Login with valid credentials")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Verify login successful")
        take_screenshot("02_logged_in")
        
        TestLogger.step("Open navigation menu")
        pages.products_page.open_menu()
        
        TestLogger.step("Menu opened successfully")
        take_screenshot("03_menu_opened")
        
        TestLogger.step("Click logout button")
        pages.menu_page.click_logout()
        
        TestLogger.step("Logout clicked")
        take_screenshot("04_logout_clicked")
        
        TestLogger.step("Verify redirected to login screen")
        assert pages.login_page.is_username_field_displayed(), "Not back on login screen"
        
        TestLogger.step("Logout successful - Back on login screen")
        take_screenshot("05_back_to_login")


class TestScreenshotDemo:
    
    def test_page_objects_demo(self, pages, test_data, take_screenshot):
        TestLogger.step("Application launched")
        take_screenshot("01_app_launch")
        
        TestLogger.step("Enter demo username")
        pages.login_page.enter_username("demo_user")
        take_screenshot("02_username_entered")
        
        TestLogger.step("Enter demo password")
        pages.login_page.enter_password("demo_pass")
        take_screenshot("03_password_entered")
        
        TestLogger.step("Ready to login - Demo completed")
        take_screenshot("04_ready_to_login")
        
        assert True

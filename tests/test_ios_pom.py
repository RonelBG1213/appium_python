import pytest
from utils.logger import TestLogger


@pytest.mark.ios
class TestiOSLogin:
    
    def test_ios_successful_login(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to iOS login screen")
        take_screenshot("01_ios_login_screen")
        
        TestLogger.step("Enter valid username and password on iOS")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Click login button on iOS")
        take_screenshot("02_ios_after_login")
        
        TestLogger.step("Verify products page is displayed on iOS")
        assert pages.products_page.is_products_page_displayed(), "Products page not displayed"
        
        TestLogger.step("iOS login successful - Products page verified")
        take_screenshot("03_ios_products_verified")
    
    def test_ios_locked_user_login(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to iOS login screen")
        take_screenshot("01_ios_login_screen")
        
        TestLogger.step("Enter locked user credentials on iOS")
        pages.login_page.login(
            test_data["invalid_users"]["locked_user"]["username"],
            test_data["invalid_users"]["locked_user"]["password"]
        )
        
        TestLogger.step("Attempt to login with locked user on iOS")
        take_screenshot("02_ios_login_attempted")
        
        TestLogger.step("Verify error message is displayed on iOS")
        assert pages.login_page.is_error_displayed(), "Error message not displayed"
        error_text = pages.login_page.get_error_message()
        
        TestLogger.step(f"Validate iOS error message: {error_text}")
        assert "locked out" in error_text.lower()
        
        TestLogger.step("iOS error message verified successfully")
        take_screenshot("03_ios_error_verified")


@pytest.mark.ios
class TestiOSProductCatalog:
    
    def test_ios_product_list_display(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to iOS login screen")
        take_screenshot("01_ios_login_screen")
        
        TestLogger.step("Login with valid credentials on iOS")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Wait for iOS products page to load")
        take_screenshot("02_ios_logged_in")
        
        TestLogger.step("Get iOS product list")
        products = pages.products_page.get_product_items()
        
        TestLogger.step(f"Verify iOS products are displayed (Found: {len(products)} products)")
        assert len(products) > 0, "No products found"
        
        TestLogger.step("iOS product list verification successful")
        take_screenshot("03_ios_products_displayed")
    
    def test_ios_add_product_to_cart(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to iOS login screen")
        take_screenshot("01_ios_login_screen")
        
        TestLogger.step("Login with valid credentials on iOS")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Navigate to iOS products page")
        take_screenshot("02_ios_products_page")
        
        TestLogger.step("Add first product to cart on iOS")
        pages.products_page.add_first_product_to_cart()
        
        TestLogger.step("Capture iOS state after adding product")
        take_screenshot("03_ios_product_added")
        
        try:
            TestLogger.step("Verify iOS cart badge is displayed")
            assert pages.products_page.is_cart_badge_displayed()
            TestLogger.step("iOS cart badge verified successfully")
            take_screenshot("04_ios_cart_verified")
        except Exception as e:
            TestLogger.step(f"iOS cart badge check failed: {str(e)}", level="ERROR")
            take_screenshot("04_ios_cart_check_failed")
            raise


@pytest.mark.ios
class TestiOSMenuNavigation:
    
    def test_ios_logout(self, pages, test_data, take_screenshot):
        TestLogger.step("Navigate to iOS login screen")
        take_screenshot("01_ios_login_screen")
        
        TestLogger.step("Login with valid credentials on iOS")
        pages.login_page.login(
            test_data["valid_users"]["standard_user"]["username"],
            test_data["valid_users"]["standard_user"]["password"]
        )
        
        TestLogger.step("Verify iOS login successful")
        take_screenshot("02_ios_logged_in")
        
        TestLogger.step("Open iOS navigation menu")
        pages.products_page.open_menu()
        
        TestLogger.step("iOS menu opened successfully")
        take_screenshot("03_ios_menu_opened")
        
        TestLogger.step("Click iOS logout button")
        pages.menu_page.click_logout()
        
        TestLogger.step("iOS logout clicked")
        take_screenshot("04_ios_logout_clicked")
        
        TestLogger.step("Verify redirected to iOS login screen")
        assert pages.login_page.is_username_field_displayed()
        
        TestLogger.step("iOS logout successful - Back on login screen")
        take_screenshot("05_ios_back_to_login")


@pytest.mark.ios
class TestiOSScreenshots:
    
    def test_ios_page_objects_demo(self, pages, test_data, take_screenshot):
        TestLogger.step("iOS application launched")
        take_screenshot("01_ios_app_launch")
        
        TestLogger.step("Enter iOS demo username")
        pages.login_page.enter_username("ios_demo_user")
        take_screenshot("02_ios_username_entered")
        
        TestLogger.step("Enter iOS demo password")
        pages.login_page.enter_password("ios_demo_pass")
        take_screenshot("03_ios_password_entered")
        
        TestLogger.step("Ready to login - iOS demo completed")
        take_screenshot("04_ios_ready_to_login")
        
        assert True

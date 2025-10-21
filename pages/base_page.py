from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.logger import TestLogger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator_type, locator_value):
        return self.wait.until(
            EC.presence_of_element_located((locator_type, locator_value))
        )
    
    def find_elements(self, locator_type, locator_value):
        return self.driver.find_elements(locator_type, locator_value)
    
    def click(self, locator_type, locator_value):
        element = self.wait.until(
            EC.element_to_be_clickable((locator_type, locator_value))
        )
        element.click()
    
    def send_keys(self, locator_type, locator_value, text):
        element = self.find_element(locator_type, locator_value)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator_type, locator_value):
        """Get text from element, trying multiple methods"""
        try:
            element = self.find_element(locator_type, locator_value)
            
            # Try text property first
            text = element.text
            if text and text.strip():
                return text.strip()
            
            # Try common attributes
            for attr in ['value', 'label', 'name', 'content-desc', 'text']:
                try:
                    text = element.get_attribute(attr)
                    if text and text.strip():
                        return text.strip()
                except:
                    continue
            
            TestLogger.warning(f"Could not extract text from element: {locator_value}")
            return ""
        except Exception as e:
            TestLogger.error(f"Error getting text from element {locator_value}: {str(e)}")
            return ""
    
    def is_displayed(self, locator_type, locator_value):
        """Check if element is displayed with improved error handling"""
        try:
            element = self.wait.until(
                EC.presence_of_element_located((locator_type, locator_value))
            )
            return element.is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False
        except Exception as e:
            TestLogger.warning(f"Error checking if element is displayed: {str(e)}")
            return False
    
    def wait_for_element(self, locator_type, locator_value, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(
            EC.presence_of_element_located((locator_type, locator_value))
        )


class AndroidBasePage(BasePage):
    """Android-specific base page"""
    pass


class iOSBasePage(BasePage):
    """iOS-specific base page"""
    pass

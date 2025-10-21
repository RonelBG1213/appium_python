# 📱 Appium Python Mobile Testing Framework

A comprehensive, production-ready mobile testing framework using Appium, Python, and pytest. This framework supports both **Android** and **iOS** platforms with a clean Page Object Model (POM) architecture and platform-specific implementations.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Running Tests](#running-tests)
- [Page Object Model Architecture](#page-object-model-architecture)
- [Logger Utility](#logger-utility)
- [Writing Tests](#writing-tests)
- [Test Reports](#test-reports)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## 🎯 Overview

This framework is designed for mobile application testing using Appium 2.x with support for:
- ✅ **Android** testing via UIAutomator2 driver
- ✅ **iOS** testing via XCUITest driver
- ✅ **Page Object Model** pattern with platform separation
- ✅ **Parallel test execution** using pytest-xdist
- ✅ **HTML test reports** with screenshots
- ✅ **Pytest fixtures** for driver management
- ✅ **Lazy initialization** for optimal performance
- ✅ **Comprehensive logging** with colored console output and HTML integration

**Test Application:** Sauce Labs Mobile Sample App (Android & iOS)

---

## ✨ Features

- 🏗️ **Modular Architecture**: Clean separation of concerns with POM pattern
- 🔀 **Platform Separation**: Dedicated Android and iOS page objects
- 🚀 **Lazy Loading**: Page objects initialized only when needed using `@cached_property`
- 🏭 **Factory Pattern**: Automatic platform-specific page manager selection
- 🧪 **Pytest Integration**: Full pytest support with fixtures and markers
- 📊 **HTML Reports**: Detailed test reports with screenshots and metadata
- ⚡ **Parallel Execution**: Run tests concurrently for faster feedback
- 🔧 **Flexible Configuration**: Easy capability and test data management
- 📸 **Screenshot Support**: Automatic screenshots on test failures
- 🎨 **Clean Code**: Optimized, maintainable, and well-documented
- 📝 **Comprehensive Logging**: Colored console output, file logging, and HTML report integration

---

## 🛠️ Tech Stack

### Core Technologies

| Component | Version | Description |
|-----------|---------|-------------|
| **Python** | 3.13.7 | Programming language |
| **Appium** | 2.5.4 | Mobile automation server |
| **pytest** | 8.4.2 | Testing framework |
| **Appium-Python-Client** | 5.2.4 | Python bindings for Appium |

### Appium Drivers

| Driver | Version | Platform | Automation |
|--------|---------|----------|------------|
| **UIAutomator2** | 2.32.2 | Android | UiAutomator2 |
| **XCUITest** | 9.5.0 | iOS/tvOS | XCUITest |

### Testing Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pytest-html | 4.1.1 | HTML test reports |
| pytest-metadata | 3.1.1 | Test metadata in reports |
| pytest-xdist | 3.8.0 | Parallel test execution |
| pillow | 12.0.0 | Screenshot handling |

---

## 📁 Project Structure

```
appium_python/
├── README.md                      # This file
├── requirements.txt               # Python dependencies
├── config.py                      # Configuration and capabilities
├── conftest.py                    # Pytest fixtures and hooks
├── run_tests.sh                   # Test execution script
│
├── apps/                          # Mobile applications
│   ├── android/
│   │   └── Android.SauceLabs.Mobile.Sample.app.2.7.1.apk
│   └── ios/
│       └── iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app
│
├── pages/                         # Page Object Model
│   ├── __init__.py               # Package marker
│   ├── base_page.py              # Base classes (BasePage, AndroidBasePage, iOSBasePage)
│   ├── page_manager.py           # Factory function: get_page_manager()
│   │
│   ├── android/                  # Android-specific pages
│   │   ├── __init__.py
│   │   ├── page_manager.py      # AndroidPageManager
│   │   ├── login_page.py        # AndroidLoginPage
│   │   ├── products_page.py     # AndroidProductsPage
│   │   └── menu_page.py         # AndroidMenuPage
│   │
│   └── ios/                      # iOS-specific pages
│       ├── __init__.py
│       ├── page_manager.py      # iOSPageManager
│       ├── login_page.py        # iOSLoginPage
│       ├── products_page.py     # iOSProductsPage
│       └── menu_page.py         # iOSMenuPage
│
├── tests/                         # Test cases
│   ├── test_android_pom.py       # Android test suite (6 tests)
│   └── test_ios_pom.py           # iOS test suite (6 tests)
│
├── utils/                         # Utility modules
│   ├── __init__.py               # Package marker
│   ├── logger.py                 # TestLogger utility
│   ├── logger_example.py         # Logger usage examples
│   └── README.md                # Logger documentation
│
├── reports/                       # Test reports (generated)
│   └── report.html
│
├── screenshots/                   # Test screenshots (generated)
│
├── logs/                          # Log files (generated)
│   └── test_execution_TIMESTAMP.log
│
└── venv/                          # Virtual environment
```

---

## 📦 Prerequisites

### System Requirements

#### For macOS:
```bash
# Required
- macOS 10.15+ (Catalina or later)
- Xcode 12+ (for iOS testing)
- Xcode Command Line Tools
- Homebrew

# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### For Android Testing:
```bash
# Android Studio or Android SDK
- Android SDK Platform Tools
- Android Emulator or Real Device
- USB Debugging enabled on device

# Environment Variables
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/platform-tools
export PATH=$PATH:$ANDROID_HOME/tools
```

#### For iOS Testing:
```bash
# Required (macOS only)
- Xcode installed
- iOS Simulator or Real Device
- Developer Certificate (for real devices)

# Check Xcode
xcode-select --install
```

### Software Requirements

1. **Node.js & npm** (for Appium)
   ```bash
   # Install Node.js (v18 or later recommended)
   brew install node
   
   # Verify installation
   node --version  # Should be v18+
   npm --version   # Should be 9+
   ```

2. **Appium Server**
   ```bash
   # Install Appium globally
   npm install -g appium@2.5.4
   
   # Verify installation
   appium --version  # Should show: 2.5.4
   ```

3. **Appium Drivers**
   ```bash
   # Install UIAutomator2 driver (for Android)
   appium driver install uiautomator2@2.32.2
   
   # Install XCUITest driver (for iOS)
   appium driver install xcuitest@9.5.0
   
   # Verify drivers
   appium driver list
   # Should show:
   # ✔ uiautomator2@2.32.2 [installed (npm)]
   # ✔ xcuitest@9.5.0 [installed (npm)]
   ```

4. **Python 3.13+**
   ```bash
   # Install Python (if not installed)
   brew install python@3.13
   
   # Verify installation
   python3 --version  # Should show: Python 3.13.x
   ```

5. **iOS Additional Setup** (macOS only)
   ```bash
   # Install Carthage (for WebDriverAgent)
   brew install carthage
   
   # Verify iOS Simulator
   xcrun simctl list devices
   ```

---

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd appium_python
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### 3. Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Installation
```bash
# Check installed packages
pip list

# Expected output should include:
# Appium-Python-Client    5.2.4
# pytest                  8.4.2
# pytest-html             4.1.1
# pytest-metadata         3.1.1
# pytest-xdist            3.8.0
# pillow                  12.0.0
```

### 5. Start Appium Server
```bash
# Start Appium server (in a separate terminal)
appium

# Server should start on http://localhost:4723
# Keep this terminal running during test execution
```

---

## ⚙️ Configuration

### `config.py` - Main Configuration File

#### Appium Server
```python
APPIUM_SERVER_URL = "http://localhost:4723"
```

#### Android Capabilities
```python
ANDROID_CAPABILITIES = {
    "platform_name": "Android",
    "device_name": "Pixel 9aTest",           # Your device/emulator name
    "app_package": "com.swaglabsmobileapp",
    "app_activity": "com.swaglabsmobileapp.MainActivity",
    "automation_name": "uiautomator2",
    "auto_grant_permissions": True,
    "no_reset": False,
    "app": "apps/android/Android.SauceLabs.Mobile.Sample.app.2.7.1.apk"
}
```

#### iOS Capabilities
```python
IOS_CAPABILITIES = {
    "platform_name": "iOS",
    "platform_version": "26.0",              # iOS version
    "device_name": "iPhone 13 Pro Max",     # Simulator name
    "udid": "87FF9EDE-C014-487A-8B1C-6D3D721FCB3B",  # Device/Simulator UDID
    "automation_name": "XCUITest",
    "no_reset": False,
    "auto_accept_alerts": True,
    "app": "apps/ios/iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app"
}
```

#### Test Data
```python
TEST_DATA = {
    "valid_users": {
        "standard_user": {
            "username": "standard_user",
            "password": "secret_sauce"
        }
    },
    "invalid_users": {
        "locked_user": {
            "username": "locked_out_user",
            "password": "secret_sauce"
        }
    }
}
```

#### Driver Versions
```python
DRIVER_VERSIONS = {
    "uiautomator2": "2.32.2",
    "xcuitest": "9.5.0"
}
```

### Getting Device Information

#### Android Device/Emulator:
```bash
# List connected devices
adb devices

# Get device info
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
```

#### iOS Simulator:
```bash
# List available simulators
xcrun simctl list devices

# Get UDID from the list
# Example: iPhone 13 Pro Max (87FF9EDE-C014-487A-8B1C-6D3D721FCB3B)
```

---

## 🎮 Usage

### Starting Appium Server

**Option 1: Command Line**
```bash
# Start server with default settings
appium

# Start with custom port
appium --port 4724

# Start with logging
appium --log-level debug
```

**Option 2: Appium Inspector** (GUI)
```bash
# Download from: https://github.com/appium/appium-inspector/releases
# Start Appium Inspector and use it to start server and inspect elements
```

---

## 🧪 Running Tests

### Using the Test Runner Script

#### Run Android Tests
```bash
# Make script executable (first time only)
chmod +x run_tests.sh

# Run all Android tests
./run_tests.sh --platform android

# Run with custom device
./run_tests.sh --platform android --device-name "Pixel 6"

# Run with custom UDID
./run_tests.sh --platform android --udid "emulator-5554"
```

#### Run iOS Tests
```bash
# Run all iOS tests
./run_tests.sh --platform ios

# Run with custom device and iOS version
./run_tests.sh --platform ios \
  --device-name "iPhone 14 Pro" \
  --platform-version "17.0" \
  --udid "YOUR-SIMULATOR-UDID"
```

### Using pytest Directly

#### Basic Commands
```bash
# Activate virtual environment
source venv/bin/activate

# Run all Android tests
pytest tests/test_android_pom.py --platform android --device-name "Pixel 9aTest"

# Run all iOS tests
pytest tests/test_ios_pom.py --platform ios --device-name "iPhone 13 Pro Max"

# Run specific test
pytest tests/test_android_pom.py::TestLogin::test_successful_login --platform android
```

#### Advanced Options
```bash
# Run with HTML report
pytest tests/ --platform android --html=reports/report.html --self-contained-html

# Run tests in parallel (4 workers)
pytest tests/ --platform android -n 4

# Run with verbose output
pytest tests/ --platform android -v

# Run with detailed output
pytest tests/ --platform android -vv

# Run and stop on first failure
pytest tests/ --platform android -x

# Run only failed tests from last run
pytest tests/ --platform android --lf

# Run tests matching a keyword
pytest tests/ -k "login" --platform android
```

#### Collect Tests (Dry Run)
```bash
# List all tests without running
pytest --collect-only tests/

# List Android tests
pytest --collect-only tests/test_android_pom.py

# List iOS tests
pytest --collect-only tests/test_ios_pom.py
```

### Custom pytest Options

The framework supports custom command-line options:

```bash
pytest tests/ \
  --platform android \              # Required: 'android' or 'ios'
  --device-name "Pixel 9aTest" \   # Optional: Override device name
  --udid "emulator-5554" \         # Optional: Specific device UDID
  --platform-version "14.0"        # Optional: Platform version
```

---

## 🏗️ Page Object Model Architecture

### Design Pattern

The framework uses a **platform-separated Page Object Model** with the following components:

#### 1. Base Page Classes (`pages/base_page.py`)

```python
class BasePage:
    """Common functionality for all platforms"""
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

class AndroidBasePage(BasePage):
    """Android-specific base functionality"""
    pass

class iOSBasePage(BasePage):
    """iOS-specific base functionality"""
    pass
```

#### 2. Platform-Specific Pages

**Android Example** (`pages/android/login_page.py`):
```python
from pages.base_page import AndroidBasePage
from appium.webdriver.common.appiumby import AppiumBy

class AndroidLoginPage(AndroidBasePage):
    # Locators
    USERNAME_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    
    def login(self, username, password):
        self.find_element(self.USERNAME_FIELD).send_keys(username)
        self.find_element(self.PASSWORD_FIELD).send_keys(password)
        self.find_element(self.LOGIN_BUTTON).click()
```

**iOS Example** (`pages/ios/login_page.py`):
```python
from pages.base_page import iOSBasePage
from appium.webdriver.common.appiumby import AppiumBy

class iOSLoginPage(iOSBasePage):
    # iOS-specific locators (may differ from Android)
    USERNAME_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    
    def login(self, username, password):
        self.find_element(self.USERNAME_FIELD).send_keys(username)
        self.find_element(self.PASSWORD_FIELD).send_keys(password)
        self.find_element(self.LOGIN_BUTTON).click()
```

#### 3. Page Managers

**Platform-Specific Manager** (`pages/android/page_manager.py`):
```python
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
```

**Factory Function** (`pages/page_manager.py`):
```python
from pages.android.page_manager import AndroidPageManager
from pages.ios.page_manager import iOSPageManager

def get_page_manager(driver, platform):
    """Returns platform-specific PageManager"""
    if platform.lower() == "android":
        return AndroidPageManager(driver)
    elif platform.lower() == "ios":
        return iOSPageManager(driver)
    else:
        raise ValueError(f"Unsupported platform: {platform}")
```

### Architecture Benefits

✅ **Separation of Concerns**: Platform-specific code isolated  
✅ **Lazy Loading**: Page objects created only when accessed  
✅ **Single Responsibility**: Each class has one clear purpose  
✅ **Easy Maintenance**: Changes to one platform don't affect the other  
✅ **Scalable**: Easy to add new pages or platforms  
✅ **Testable**: Clean interfaces for unit testing  

---

## 📝 Logger Utility

The framework includes a comprehensive `TestLogger` utility for enhanced test visibility and debugging.

### Features

- 🎨 **Colored Console Output**: Different colors for different log levels
- 📄 **File Logging**: All logs saved to timestamped files in `logs/` directory
- 📊 **HTML Report Integration**: Test steps displayed as formatted tables in reports
- 🔄 **Automatic Integration**: Works seamlessly with pytest hooks
- 📝 **Step-by-Step Logging**: Track test execution flow

### Basic Usage

```python
from utils.logger import TestLogger

def test_example(self, pages, test_data):
    # Log test steps (will appear in HTML report)
    TestLogger.step("Navigate to login screen")
    
    TestLogger.step("Enter valid credentials")
    pages.login_page.login("user", "pass")
    
    TestLogger.step("Verify products page is displayed")
    assert pages.products_page.is_on_products_page()
    
    TestLogger.step("Login successful")
```

### Log Levels

```python
TestLogger.info("Informational message")      # Green
TestLogger.debug("Debug information")         # Cyan
TestLogger.warning("Warning message")         # Yellow
TestLogger.error("Error message")             # Red
TestLogger.critical("Critical failure")       # Magenta
```

### Console Output Example

```
11:05:42 | INFO     | 🔧 Initializing driver for platform: android
11:05:42 | DEBUG    | Setting up Android capabilities...
11:05:42 | INFO     | 📱 Connecting to Appium server: http://localhost:4723
11:05:42 | INFO     | ✅ Driver initialized successfully for android

================================================================================
🚀 TEST STARTED: test_successful_login
================================================================================
11:05:43 | INFO     | 📝 STEP: Navigate to login screen
11:05:43 | INFO     | 📝 STEP: Enter valid username and password
11:05:44 | INFO     | 📝 STEP: Verify products page is displayed
11:05:44 | INFO     | 📝 STEP: Login successful - Products page verified
================================================================================
✅ TEST PASSED: test_successful_login
================================================================================
```

### HTML Report Integration

Test steps are automatically displayed in HTML reports as a formatted table:

| Time | Level | Step Description |
|------|-------|-----------------|
| 2025-10-21 11:05:43 | <span style="color:#4CAF50">**INFO**</span> | Navigate to login screen |
| 2025-10-21 11:05:43 | <span style="color:#4CAF50">**INFO**</span> | Enter valid username and password |
| 2025-10-21 11:05:44 | <span style="color:#4CAF50">**INFO**</span> | Verify products page is displayed |
| 2025-10-21 11:05:44 | <span style="color:#4CAF50">**INFO**</span> | Login successful - Products page verified |

### Log Files

All logs are automatically saved to:
```
logs/test_execution_YYYYMMDD_HHMMSS.log
```

**Example log file content:**
```
2025-10-21 11:05:42 | INFO     | TestAutomation | 🔧 Initializing driver for platform: android
2025-10-21 11:05:42 | DEBUG    | TestAutomation | Setting up Android capabilities...
2025-10-21 11:05:42 | INFO     | TestAutomation | 📱 Connecting to Appium server
2025-10-21 11:05:42 | INFO     | TestAutomation | ✅ Driver initialized successfully
2025-10-21 11:05:43 | INFO     | TestAutomation | 📝 STEP: Navigate to login screen
```

### Advanced Usage

**Error Handling with Logging:**
```python
try:
    TestLogger.step("Verify cart badge is displayed")
    assert pages.cart.is_badge_displayed()
    TestLogger.step("Cart badge verified successfully")
except Exception as e:
    TestLogger.step(f"Cart badge check failed: {str(e)}", level="ERROR")
    raise
```

**Dynamic Step Messages:**
```python
products = pages.products_page.get_product_items()
TestLogger.step(f"Found {len(products)} products on page")
```

**For complete logger documentation, see:** [`utils/README.md`](utils/README.md)

---

## 📝 Writing Tests

### Test Structure

```python
import pytest
from config import TEST_DATA

class TestLogin:
    """Login functionality tests"""
    
    def test_successful_login(self, pages):
        """Test login with valid credentials"""
        # Arrange
        user = TEST_DATA["valid_users"]["standard_user"]
        
        # Act
        pages.login_page.login(user["username"], user["password"])
        
        # Assert
        assert pages.products_page.is_on_products_page()
    
    def test_locked_user_login(self, pages):
        """Test login with locked user"""
        # Arrange
        user = TEST_DATA["invalid_users"]["locked_user"]
        
        # Act
        pages.login_page.login(user["username"], user["password"])
        
        # Assert
        error = pages.login_page.get_error_message()
        assert "locked out" in error.lower()
```

### Using Fixtures

The framework provides a `pages` fixture that automatically selects the correct page manager:

```python
def test_example(pages):
    # 'pages' automatically provides AndroidPageManager or iOSPageManager
    # based on --platform command-line option
    
    pages.login_page.login("user", "pass")      # Lazy-loaded
    pages.products_page.get_product_count()     # Lazy-loaded
    pages.menu_page.logout()                     # Lazy-loaded
```

### Test Organization

```python
# Group related tests in classes
class TestLogin:
    """Login tests"""
    pass

class TestProductCatalog:
    """Product catalog tests"""
    pass

class TestMenuNavigation:
    """Menu and navigation tests"""
    pass
```

### Adding Screenshots

```python
def test_with_screenshot(driver, pages):
    """Test with manual screenshot"""
    pages.login_page.login("user", "pass")
    
    # Take screenshot
    screenshot_path = "screenshots/login_success.png"
    driver.save_screenshot(screenshot_path)
    
    assert pages.products_page.is_on_products_page()
```

---

## 📊 Test Reports

### HTML Reports

Tests automatically generate HTML reports with:
- ✅ Test execution summary
- ✅ Pass/Fail status for each test
- ✅ Execution time
- ✅ Screenshots (on failures)
- ✅ Environment metadata

**Location**: `reports/report.html`

**View Report**:
```bash
# Open report in browser (macOS)
open reports/report.html

# Or manually navigate to the file and open it
```

### Report Contents

1. **Summary Section**
   - Total tests run
   - Passed/Failed/Skipped counts
   - Total execution time
   - Environment info (Python version, platform, etc.)

2. **Test Details**
   - Individual test results
   - Execution time per test
   - Failure messages and stack traces
   - Screenshots (if configured)

3. **Metadata**
   - Platform (Android/iOS)
   - Device name
   - Appium version
   - Python version
   - Driver versions
   - Timestamp

---

## 🔧 Troubleshooting

### Common Issues

#### 1. Appium Server Not Running
**Error**: `selenium.common.exceptions.WebDriverException: Message: Can not connect to Appium server`

**Solution**:
```bash
# Start Appium server
appium

# Verify server is running
curl http://localhost:4723/status
```

#### 2. Driver Not Found
**Error**: `Could not find a driver for automationName 'UiAutomator2'`

**Solution**:
```bash
# Install missing driver
appium driver install uiautomator2

# Verify installation
appium driver list
```

#### 3. Android Device Not Detected
**Error**: `error: no devices/emulators found`

**Solution**:
```bash
# Check connected devices
adb devices

# Restart adb server
adb kill-server
adb start-server

# Check again
adb devices
```

#### 4. iOS Simulator Not Found
**Error**: `Could not find a device with UDID`

**Solution**:
```bash
# List available simulators
xcrun simctl list devices

# Boot a simulator
xcrun simctl boot "iPhone 13 Pro Max"

# Verify simulator is running
xcrun simctl list devices | grep Booted
```

#### 5. WebDriverAgent Build Failed (iOS)
**Error**: `xcodebuild failed with code 65`

**Solution**:
```bash
# Rebuild WebDriverAgent
appium driver run xcuitest build-wda

# Open WDA in Xcode and sign manually
appium driver run xcuitest open-wda
```

#### 6. Module Import Errors
**Error**: `ModuleNotFoundError: No module named 'pages'`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Run from project root directory
cd /path/to/appium_python
pytest tests/
```

#### 7. App Not Found
**Error**: `The application at '...' does not exist`

**Solution**:
```bash
# Verify app path in config.py
# Check if apps exist
ls -la apps/android/*.apk
ls -la apps/ios/*.app

# Update paths in config.py if needed
```

---

## 🤝 Contributing

### Adding New Tests

1. **Create test file** in `tests/` directory
2. **Import necessary modules**:
   ```python
   import pytest
   from config import TEST_DATA
   ```
3. **Write test functions** using `pages` fixture
4. **Run tests** to verify

### Adding New Pages

1. **Create page class** in appropriate platform directory:
   - Android: `pages/android/your_page.py`
   - iOS: `pages/ios/your_page.py`

2. **Inherit from platform base**:
   ```python
   from pages.base_page import AndroidBasePage
   
   class AndroidYourPage(AndroidBasePage):
       # Your implementation
       pass
   ```

3. **Add to PageManager**:
   ```python
   # In pages/android/page_manager.py
   @cached_property
   def your_page(self):
       return AndroidYourPage(self.driver)
   ```

4. **Update both platforms** (Android and iOS)

### Code Style

- Follow **PEP 8** style guide
- Use **meaningful variable names**
- Add **docstrings** to classes and methods
- Keep methods **focused and small**
- Use **type hints** where appropriate

---

## 📄 License

This project is for educational and testing purposes.

---

## 📞 Support

For issues, questions, or contributions:
- 🐛 **Bug Reports**: Create an issue with detailed description
- 💡 **Feature Requests**: Submit an issue with "enhancement" label
- 📧 **Contact**: [Your contact information]

---

## 🙏 Acknowledgments

- **Appium Team** - For the excellent mobile automation tool
- **Sauce Labs** - For the sample mobile applications
- **pytest Community** - For the robust testing framework
- **Python Community** - For the amazing ecosystem

---

## 📚 Additional Resources

### Documentation
- [Appium Documentation](https://appium.io/docs/en/latest/)
- [Appium Python Client](https://github.com/appium/python-client)
- [pytest Documentation](https://docs.pytest.org/)
- [Selenium Python Bindings](https://selenium-python.readthedocs.io/)

### Tutorials
- [Appium Tutorial](https://appium.io/docs/en/latest/quickstart/)
- [Mobile Testing Best Practices](https://appium.io/docs/en/latest/writing-running-appium/other/best-practices/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

### Tools
- [Appium Inspector](https://github.com/appium/appium-inspector) - Element inspection
- [Android Studio](https://developer.android.com/studio) - Android development
- [Xcode](https://developer.apple.com/xcode/) - iOS development

---

**Happy Testing! 🚀**

*Last Updated: October 21, 2025*
*Version: 1.0.0*

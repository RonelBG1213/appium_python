import pytest
import pytest_html
import datetime
from pathlib import Path
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from config import (
    APPIUM_SERVER_URL,
    ANDROID_CAPABILITIES,
    IOS_CAPABILITIES,
    DRIVER_VERSIONS,
    IMPLICIT_WAIT,
    TEST_DATA
)
from pages.page_manager import get_page_manager
from utils.logger import TestLogger


def pytest_addoption(parser):
    parser.addoption("--platform", action="store", default="android", 
                     help="Platform to run tests: android or ios")
    parser.addoption("--device-name", action="store", default=None,
                     help="Device name to run tests on")
    parser.addoption("--udid", action="store", default=None,
                     help="Device UDID for iOS devices")
    parser.addoption("--platform-version", action="store", default=None,
                     help="Platform version")


@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    reports_dir = Path("reports")
    screenshots_dir = reports_dir / "screenshots"
    logs_dir = Path("logs")
    
    reports_dir.mkdir(exist_ok=True)
    screenshots_dir.mkdir(exist_ok=True)
    logs_dir.mkdir(exist_ok=True)
    
    TestLogger.info("="*80)
    TestLogger.info("🚀 TEST EXECUTION STARTED")
    TestLogger.info("="*80)
    
    yield
    
    TestLogger.info("="*80)
    TestLogger.info("✅ TEST EXECUTION COMPLETED")
    TestLogger.info("="*80)


@pytest.fixture(scope="function")
def driver(request):
    platform = request.config.getoption("--platform").lower()
    device_name = request.config.getoption("--device-name")
    udid = request.config.getoption("--udid")
    platform_version = request.config.getoption("--platform-version")
    
    TestLogger.info(f"🔧 Initializing driver for platform: {platform}")
    
    project_root = Path(__file__).parent
    
    if platform == "android":
        TestLogger.debug("Setting up Android capabilities...")
        options = UiAutomator2Options()
        options.platform_name = ANDROID_CAPABILITIES["platform_name"]
        options.device_name = device_name or ANDROID_CAPABILITIES["device_name"]
        if platform_version:
            options.platform_version = platform_version
        options.app_package = ANDROID_CAPABILITIES["app_package"]
        options.app_activity = ANDROID_CAPABILITIES["app_activity"]
        options.automation_name = ANDROID_CAPABILITIES["automation_name"]
        options.auto_grant_permissions = ANDROID_CAPABILITIES["auto_grant_permissions"]
        options.no_reset = ANDROID_CAPABILITIES["no_reset"]
        
        app_path = ANDROID_CAPABILITIES["app"]
        if not app_path.startswith("http"):
            app_path = str(project_root / app_path)
        options.app = app_path
        
    elif platform == "ios":
        TestLogger.debug("Setting up iOS capabilities...")
        options = XCUITestOptions()
        options.platform_name = IOS_CAPABILITIES["platform_name"]
        options.platform_version = platform_version or IOS_CAPABILITIES["platform_version"]
        options.device_name = device_name or IOS_CAPABILITIES["device_name"]
        if udid:
            options.udid = udid
        elif IOS_CAPABILITIES["udid"]:
            options.udid = IOS_CAPABILITIES["udid"]
        options.automation_name = IOS_CAPABILITIES["automation_name"]
        options.no_reset = IOS_CAPABILITIES["no_reset"]
        options.auto_accept_alerts = IOS_CAPABILITIES["auto_accept_alerts"]
        
        app_path = IOS_CAPABILITIES["app"]
        if not app_path.startswith("http"):
            app_path = str(project_root / app_path)
        options.app = app_path
    else:
        raise ValueError(f"Unsupported platform: {platform}")

    driver = None
    try:
        TestLogger.info(f"📱 Connecting to Appium server: {APPIUM_SERVER_URL}")
        driver = webdriver.Remote(APPIUM_SERVER_URL, options=options)
        driver.implicitly_wait(IMPLICIT_WAIT)
        request.node.driver = driver
        request.node.platform = platform
        TestLogger.info(f"✅ Driver initialized successfully for {platform}")
        yield driver
    except Exception as e:
        TestLogger.error(f"❌ Failed to initialize driver: {str(e)}")
        raise
    finally:
        if driver:
            try:
                TestLogger.info("🔄 Closing driver session...")
                driver.quit()
                TestLogger.info("✅ Driver session closed successfully")
            except Exception:
                pass


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    # Store report in item for status determination
    setattr(item, f"rep_{report.when}", report)
    
    if report.when == "call":
        if hasattr(item, 'driver') and item.driver:
            # Add test steps to report
            test_steps = TestLogger.get_test_steps()
            if test_steps:
                if not hasattr(report, "extra"):
                    report.extra = []
                
                # Create HTML table for test steps
                steps_html = '<div style="margin: 10px 0;"><h3>📝 Test Steps:</h3><table style="border-collapse: collapse; width: 100%;">'
                steps_html += '<tr style="background-color: #f2f2f2;"><th style="border: 1px solid #ddd; padding: 8px; text-align: left;">Time</th><th style="border: 1px solid #ddd; padding: 8px; text-align: left;">Level</th><th style="border: 1px solid #ddd; padding: 8px; text-align: left;">Step Description</th></tr>'
                
                for step in test_steps:
                    level_color = {
                        'INFO': '#4CAF50',
                        'WARNING': '#FF9800',
                        'ERROR': '#F44336',
                        'DEBUG': '#2196F3'
                    }.get(step['level'], '#000000')
                    
                    steps_html += f'<tr><td style="border: 1px solid #ddd; padding: 8px;">{step["timestamp"]}</td>'
                    steps_html += f'<td style="border: 1px solid #ddd; padding: 8px; color: {level_color}; font-weight: bold;">{step["level"]}</td>'
                    steps_html += f'<td style="border: 1px solid #ddd; padding: 8px;">{step["message"]}</td></tr>'
                
                steps_html += '</table></div>'
                report.extra.append(pytest_html.extras.html(steps_html))
            
            # Add screenshots
            if report.failed:
                screenshot_path = capture_screenshot(item.driver, item.name, item.platform, "failure")
                if screenshot_path:
                    if not hasattr(report, "extra"):
                        report.extra = []
                    extra_html = f'<div><img src="{screenshot_path}" alt="screenshot" style="width:600px;height:auto;" onclick="window.open(this.src)" /></div>'
                    report.extra.append(pytest_html.extras.html(extra_html))
            
            if hasattr(item, 'screenshots') and item.screenshots:
                if not hasattr(report, "extra"):
                    report.extra = []
                for screenshot_info in item.screenshots:
                    screenshot_path = screenshot_info['path']
                    screenshot_name = screenshot_info['name']
                    extra_html = f'<div><strong>{screenshot_name}</strong><br><img src="{screenshot_path}" alt="{screenshot_name}" style="width:400px;height:auto;" onclick="window.open(this.src)" /></div>'
                    report.extra.append(pytest_html.extras.html(extra_html))


def capture_screenshot(driver, test_name, platform, screenshot_type="manual"):
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{platform}_{test_name}_{screenshot_type}_{timestamp}.png"
        screenshot_path = Path("reports/screenshots") / filename
        screenshot_data = driver.get_screenshot_as_png()
        with open(screenshot_path, "wb") as f:
            f.write(screenshot_data)
        return screenshot_path
    except Exception:
        return None


@pytest.fixture
def take_screenshot(request):
    screenshots = []
    request.node.screenshots = screenshots
    
    def _take_screenshot(name="manual_screenshot"):
        if hasattr(request.node, 'driver') and request.node.driver:
            screenshot_path = capture_screenshot(request.node.driver, request.node.name, request.node.platform, name)
            if screenshot_path:
                screenshots.append({'name': name, 'path': screenshot_path})
            return screenshot_path
        return None
    return _take_screenshot


def pytest_configure(config):
    if hasattr(config, '_metadata'):
        config._metadata["Test Environment"] = "Appium Mobile Testing"
        config._metadata["Driver Versions"] = DRIVER_VERSIONS


def pytest_html_report_title(report):
    report.title = "Appium Mobile Test Report"


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_setup(item):
    """Hook called before each test execution"""
    TestLogger.test_start(item.name)
    yield


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_teardown(item):
    """Hook called after each test execution"""
    outcome = yield
    
    # Determine test status
    if hasattr(item, 'rep_call'):
        if item.rep_call.passed:
            TestLogger.test_end(item.name, "PASSED")
        elif item.rep_call.failed:
            TestLogger.test_end(item.name, "FAILED")
        elif item.rep_call.skipped:
            TestLogger.test_end(item.name, "SKIPPED")
    else:
        TestLogger.test_end(item.name, "UNKNOWN")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_protocol(item, nextitem):
    """Store test reports for status determination"""
    yield
    
    # Store reports in item for later access
    if hasattr(item, 'rep_setup'):
        return
    
    reports = {}
    for key in ['rep_setup', 'rep_call', 'rep_teardown']:
        if hasattr(item, key):
            reports[key] = getattr(item, key)
    
    for key, report in reports.items():
        setattr(item, key, report)


@pytest.fixture(scope="session")
def test_data():
    return TEST_DATA


@pytest.fixture
def pages(driver, request):
    platform = request.config.getoption("--platform")
    return get_page_manager(driver, platform)
from pages.android.page_manager import AndroidPageManager
from pages.ios.page_manager import iOSPageManager


def get_page_manager(driver, platform):
    """Factory function to return platform-specific PageManager"""
    if platform.lower() == "android":
        return AndroidPageManager(driver)
    elif platform.lower() == "ios":
        return iOSPageManager(driver)
    else:
        raise ValueError(f"Unsupported platform: {platform}")

APPIUM_SERVER_URL = "http://localhost:4723"

ANDROID_APP_PATH = "apps/android/Android.SauceLabs.Mobile.Sample.app.2.7.1.apk"
IOS_APP_PATH = "apps/ios/iOS.Simulator.SauceLabs.Mobile.Sample.app.2.7.1.app"

ANDROID_CAPABILITIES = {
    "platform_name": "Android",
    "device_name": "Pixel 9aTest",
    "app_package": "com.swaglabsmobileapp",
    "app_activity": "com.swaglabsmobileapp.MainActivity",
    "automation_name": "uiautomator2",
    "auto_grant_permissions": True,
    "no_reset": False,
    "app": ANDROID_APP_PATH
}

IOS_CAPABILITIES = {
    "platform_name": "iOS",
    "platform_version": "26.0",
    "device_name": "iPhone 13 Pro Max",
    "udid": "87FF9EDE-C014-487A-8B1C-6D3D721FCB3B",
    "automation_name": "XCUITest",
    "no_reset": False,
    "auto_accept_alerts": True,
    "app": IOS_APP_PATH
}

TEST_DATA = {
    "valid_users": {
        "standard_user": {
            "username": "standard_user",
            "password": "secret_sauce"
        },
        "problem_user": {
            "username": "problem_user", 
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

DRIVER_VERSIONS = {
    "uiautomator2": "2.32.2",
    "xcuitest": "9.5.0"
}

IMPLICIT_WAIT = 10

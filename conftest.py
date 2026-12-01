import os
from pathlib import Path
import pytest

@pytest.fixture
def driver():
    from appium import webdriver
    from appium.options.android import UiAutomator2Options
    from appium.options.ios import XCUITestOptions
    platform = os.getenv('PLATFORM', 'Android')
    app = os.getenv('APP_PATH')
    if not app:
        pytest.skip('Set APP_PATH to demo APK or iOS app')
    options = UiAutomator2Options() if platform.lower() == 'android' else XCUITestOptions()
    options.load_capabilities({'platformName':platform,'appium:deviceName':os.getenv('DEVICE_NAME','emulator-5554'),'appium:app':app,'appium:automationName':'UiAutomator2' if platform.lower()=='android' else 'XCUITest'})
    d = webdriver.Remote(os.getenv('APPIUM_URL','http://127.0.0.1:4723'), options=options)
    yield d
    d.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and 'driver' in item.funcargs:
        Path('screenshots').mkdir(exist_ok=True)
        item.funcargs['driver'].save_screenshot('screenshots/'+item.name+'.png')

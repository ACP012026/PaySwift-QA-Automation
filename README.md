# PaySwift QA assignment starter
Python 3.10+, install dependencies: `python -m pip install -r requirements.txt`.
From project root: `python -m pytest tests/unit tests/api -v` (or `pytest tests/unit tests/api`). API requires internet; latency is a strict assignment assertion. Unit tests exercise local reference logic, not real PaySwift.
For HTML: `python -m pytest tests/unit tests/api --html=report.html --self-contained-html`.
Import postman/PaySwift.json into Postman, click Send, capture response and Test Results.
Mobile: install Node, Appium, Android SDK/JDK and UiAutomator2 driver (`appium driver install uiautomator2`); start emulator and Appium. Obtain Sauce Labs My Demo App APK from its official release. In PowerShell set `$env:APP_PATH='C:\path\app.apk'` and run `python -m pytest tests/mobile -v`. iOS requires macOS/Xcode and XCUITest driver. Mobile selectors are starter assumptions and must be verified with Appium Inspector against the chosen app build; mobile tests have not been executed. No proprietary PaySwift APK is supplied.
Production negative API matrix (not supported by public mock): invalid JWT 401, forbidden account 403, invalid recipient 404, conflicting idempotency key 409, insufficient balance 422, server error 500.

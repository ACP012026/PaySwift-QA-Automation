from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DemoPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
    def element(self, name):
        return self.wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID,name)))
    def tap(self, name):
        self.element(name).click()
    def enter(self, name, value):
        self.element(name).send_keys(value)
    def login(self, username, password):
        self.tap('open menu'); self.tap('menu item log in')
        self.enter('Username input field', username)
        self.enter('Password input field', password)
        self.tap('Login button')

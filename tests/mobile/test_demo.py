from pages.demo import DemoPage
from appium.webdriver.common.appiumby import AppiumBy

def test_login_checkout(driver):
    p = DemoPage(driver)
    p.login('bob@example.com','10203040')
    p.tap('Sauce Labs Backpack'); p.tap('Add To Cart button'); p.tap('cart badge')
    assert p.element('total price').text
    p.tap('Proceed To Checkout button')
    for name,value in [('Full Name* input field','Demo User'),('Address Line 1* input field','123 Main Street'),('City* input field','Pune'),('Zip Code* input field','411001'),('Country* input field','India')]:
        p.enter(name,value)
    p.tap('To Payment button')
    for name,value in [('Full Name* input field','Demo User'),('Card Number* input field','4111111111111111'),('Expiration Date* input field','12/30'),('Security Code* input field','123')]:
        p.enter(name,value)
    p.tap('Review Order button'); p.tap('Place Order button')
    assert p.element('Checkout Complete').is_displayed()

def test_invalid_login(driver):
    p = DemoPage(driver); p.login('alice@example.com','10203040')
    assert 'locked out' in p.element('generic-error-message').text.lower()

def test_scroll_product(driver):
    p = DemoPage(driver)
    for _ in range(5):
        if driver.find_elements(AppiumBy.ACCESSIBILITY_ID,'Sauce Labs Onesie'):
            break
        if driver.capabilities['platformName'].lower() == 'android':
            size=driver.get_window_size(); driver.execute_script('mobile: scrollGesture',{'left':10,'top':100,'width':size['width']-20,'height':size['height']-200,'direction':'down','percent':0.7})
        else:
            driver.execute_script('mobile: scroll',{'direction':'down'})
    assert p.element('Sauce Labs Onesie').is_displayed()

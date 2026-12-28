from pages.selenium_login_page import LoginPage
import pytest

pytestmark = pytest.mark.ui

def test_valid(driver, base_url):
    login = LoginPage(driver, base_url)
    login.login('demo', 'demo123')
    assert login.text('welcome') == 'Welcome'

def test_invalid(driver, base_url):
    login = LoginPage(driver, base_url)
    login.login('demo', 'wrong')
    assert login.text('error') == 'Invalid credentials'

def test_empty(driver, base_url):
    login = LoginPage(driver, base_url)
    login.login('', '')
    assert login.text('error') == 'Required fields'

def test_logout(driver, base_url):
    login = LoginPage(driver, base_url)
    login.login("demo", "demo123")
    assert login.text('welcome') == 'Welcome'
    login.logout()
    assert login.text('login') == 'Login'
    #assert login.text('login') == 'Logout'

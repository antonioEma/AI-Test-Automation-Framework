from pages.playwright_login_page import LoginPage
import pytest

pytestmark = pytest.mark.ui

def test_valid(page, base_url):
    login = LoginPage(page, base_url)
    login.login('demo', 'demo123')
    login.check_text('welcome', 'Welcome')

def test_invalid(page, base_url):
    login = LoginPage(page, base_url)
    login.login('demo', 'wrong')
    login.check_text('error', 'Invalid credentials')

def test_empty(page, base_url):
    login = LoginPage(page, base_url)
    login.login('', '')
    login.check_text('error', 'Required fields')

def test_logout(page, base_url):
    login = LoginPage(page, base_url)
    login.login("demo", "demo123")
    login.logout()
    from playwright.sync_api import expect
    expect(page.get_by_role("button", name="Login")).to_be_visible()

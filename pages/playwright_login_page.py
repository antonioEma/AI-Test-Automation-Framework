from playwright.sync_api import expect

class LoginPage:
    def __init__(self, page, url):
        self.page = page
        page.goto(url)

    def login(self, username, password):
        self.page.locator('#username').fill(username)
        self.page.locator('#password').fill(password)
        self.page.get_by_role('button', name='Login').click()

    def check_text(self, element_id, text):
        expect(self.page.locator('#' + element_id)).to_have_text(text)

    def logout(self):
        self.page.get_by_role('button', name='Logout').click()

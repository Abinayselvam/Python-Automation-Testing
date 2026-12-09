
from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def open_login(self):
        self.page.goto(f"{self.base_url}/login")

    def login(self, username: str, password: str):
        self.page.locator("#username").fill(username)
        self.page.locator("#password").fill(password)
        self.page.locator("button[type='submit']").click()

    def logout(self):
        self.page.locator("a[href='/logout']").click()

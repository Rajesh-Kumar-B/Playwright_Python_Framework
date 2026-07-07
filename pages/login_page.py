from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.locator("[data-test='login-button']")
        self.error = page.locator("[data-test='error']")

    def load(self) -> None:
        self.open("/")

    def login(self, username: str, password: str) -> None:
        self.logger.info("Logging in as %s", username)
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()


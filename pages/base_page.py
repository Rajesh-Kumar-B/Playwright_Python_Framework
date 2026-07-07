from __future__ import annotations

from playwright.sync_api import Page

from framework.logger import get_logger


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    def open(self, path: str = "") -> None:
        self.logger.info("Opening page path: %s", path or "/")
        self.page.goto(path)

    def screenshot(self, path: str) -> None:
        self.page.screenshot(path=path, full_page=True)


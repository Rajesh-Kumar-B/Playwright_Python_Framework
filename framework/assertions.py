from __future__ import annotations

from playwright.sync_api import expect


class UiAssertions:
    @staticmethod
    def visible(locator, message: str = "") -> None:
        expect(locator, message).to_be_visible()

    @staticmethod
    def text(locator, expected: str, message: str = "") -> None:
        expect(locator, message).to_have_text(expected)


class ApiAssertions:
    @staticmethod
    def status_code(actual: int, expected: int) -> None:
        assert actual == expected, f"Expected status code {expected}, got {actual}"


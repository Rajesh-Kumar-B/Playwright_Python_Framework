from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.test_id("TC_UI_001")
def test_login_with_excel_data(page, test_case):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.load()
    login_page.login(
        username=str(test_case.data["username"]),
        password=str(test_case.data["password"]),
    )

    expect(inventory_page.title).to_have_text(str(test_case.data["expected_title"]))
    expect(inventory_page.inventory_items).to_have_count(6)


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.test_id("TC_UI_002")
def test_locked_out_user_error(page, test_case):
    login_page = LoginPage(page)

    login_page.load()
    login_page.login(
        username=str(test_case.data["username"]),
        password=str(test_case.data["password"]),
    )

    expect(login_page.error).to_contain_text(str(test_case.data["expected_error"]))


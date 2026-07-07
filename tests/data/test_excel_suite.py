from __future__ import annotations

import pytest


@pytest.mark.data
def test_excel_suite_has_enabled_cases(excel_cases):
    assert excel_cases, "At least one runnable test case should exist in the Excel suite"


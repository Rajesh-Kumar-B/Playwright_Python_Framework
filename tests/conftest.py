from __future__ import annotations

from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from framework.api_client import ApiClient
from framework.config import ROOT_DIR, Settings, load_settings
from framework.excel_reader import ExcelSuiteReader, TestCaseRow
from framework.logger import get_logger


logger = get_logger("pytest")


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--env", action="store", default=None, help="Environment name from config.yaml")
    parser.addoption("--excel", action="store", default=None, help="Excel suite path")
    parser.addoption("--suite", action="store", default=None, help="Excel sheet name")


@pytest.fixture(scope="session")
def settings(pytestconfig: pytest.Config) -> Settings:
    env = pytestconfig.getoption("--env")
    excel = pytestconfig.getoption("--excel")
    suite = pytestconfig.getoption("--suite")

    import os

    if env:
        os.environ["ENV"] = env
    if excel:
        os.environ["EXCEL_SUITE_PATH"] = excel
    if suite:
        os.environ["EXCEL_SUITE_NAME"] = suite

    return load_settings()


@pytest.fixture(scope="session")
def browser(settings: Settings) -> Browser:
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, settings.browser)
        browser = browser_type.launch(headless=settings.headless, slow_mo=settings.slow_mo)
        yield browser
        browser.close()


@pytest.fixture()
def context(
    browser: Browser,
    settings: Settings,
    request: pytest.FixtureRequest,
) -> BrowserContext:
    context = browser.new_context(base_url=settings.base_url)
    context.set_default_timeout(settings.timeout_ms)
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield context
    report = getattr(request.node, "rep_call", None)
    trace_dir = Path(ROOT_DIR) / "reports" / "traces"
    trace_dir.mkdir(parents=True, exist_ok=True)
    trace_path = trace_dir / f"{request.node.name}.zip"
    if report and report.failed:
        context.tracing.stop(path=str(trace_path))
        logger.info("Failure trace saved: %s", trace_path)
    else:
        context.tracing.stop()
    context.close()


@pytest.fixture()
def page(context: BrowserContext) -> Page:
    page = context.new_page()
    yield page


@pytest.fixture(scope="session")
def api_client(settings: Settings) -> ApiClient:
    return ApiClient(settings.api_base_url)


@pytest.fixture(scope="session")
def excel_cases(settings: Settings) -> list[TestCaseRow]:
    return ExcelSuiteReader(settings.excel_suite_path, settings.excel_suite_name).rows_to_run()


@pytest.fixture()
def test_case(excel_cases: list[TestCaseRow], request: pytest.FixtureRequest) -> TestCaseRow:
    test_id = request.node.get_closest_marker("test_id")
    if test_id is None:
        raise RuntimeError("Excel-driven tests must declare @pytest.mark.test_id('ID')")

    expected_id = test_id.args[0]
    matches = [case for case in excel_cases if case.test_id == expected_id]
    if not matches:
        pytest.skip(f"{expected_id} is disabled or missing in Excel suite")
    return matches[0]


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def capture_failure_screenshot(request: pytest.FixtureRequest):
    yield
    if "page" not in request.fixturenames:
        return

    report = getattr(request.node, "rep_call", None)
    if report and report.failed:
        page = request.getfixturevalue("page")
        screenshot_dir = Path(ROOT_DIR) / "reports" / "screenshots"
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = screenshot_dir / f"{request.node.name}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)
        logger.info("Failure screenshot saved: %s", screenshot_path)

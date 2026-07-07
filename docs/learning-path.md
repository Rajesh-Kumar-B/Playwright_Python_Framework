# Step-by-Step Learning Path

## Step 1: Project Skeleton

Why it happens:

An enterprise framework must make responsibilities obvious. A new engineer should know where to add a test, where to add a page action, where to add data, and where framework behavior lives.

What this project does:

- `tests/` is for test intent.
- `pages/` is for UI interaction details.
- `framework/` is for reusable technical services.
- `config/` is for environment configuration.
- `test_data/` is for externalized business data.

Lead QA view:

If test code and framework code are mixed together, maintenance cost grows every sprint. Separation gives you governance.

## Step 2: Dependency Management

Why it happens:

The framework must be reproducible on another laptop or in CI.

What this project does:

- `requirements.txt` supports simple setup.
- `pyproject.toml` describes the project in modern Python format.

Lead QA view:

Every automation repository should have one documented install path. Ambiguous setup creates flaky onboarding.

## Step 3: Configuration

Why it happens:

The same tests should run against QA, stage, or another environment without changing test code.

What this project does:

- `config/config.yaml` stores default environment values.
- `.env` and CLI options can override those defaults.
- `framework/config.py` centralizes configuration loading.

Lead QA view:

Never hard-code URLs, browser names, credentials, or suite paths directly inside tests.

## Step 4: Pytest Fixtures

Why it happens:

Fixtures are dependency injection for tests. They create the browser, page, API client, settings, and Excel data only when needed.

What this project does:

- `browser` launches Playwright once per session.
- `context` creates isolated browser sessions per test.
- `page` gives each UI test a clean tab.
- `api_client` gives API tests a reusable HTTP layer.
- `test_case` maps an automated test to an Excel row.

Lead QA view:

Good fixtures remove setup noise from tests and enforce consistency across the team.

## Step 5: Page Object Model

Why it happens:

Page objects protect tests from locator churn.

What this project does:

- `LoginPage` owns login-page selectors and actions.
- `InventoryPage` owns inventory-page selectors.
- Tests call business actions instead of raw selectors.

Lead QA view:

When UI changes, update one page object instead of every test.

## Step 6: Excel-Driven Execution

Why it happens:

Excel helps QA teams manage test data and execution flags in a familiar format.

What this project does:

- `tools/create_sample_excel.py` creates `test_data/test_suite.xlsx`.
- Rows marked `Yes` are runnable.
- `@pytest.mark.test_id("TC_UI_001")` maps a test to Excel.

Lead QA view:

Excel should control data and execution, but test logic should remain in code. Avoid turning Excel into a scripting language.

## Step 7: API Testing

Why it happens:

Enterprise test frameworks usually need both UI and API coverage.

What this project does:

- `framework/api_client.py` wraps requests.
- API tests use the client instead of calling `requests` directly.
- The sample API test uses a local server so validation is deterministic.

Lead QA view:

Use API tests for fast service validation and UI tests for critical user journeys.

## Step 8: Logging, Reporting, and Debugging

Why it happens:

When tests fail in CI, nobody is watching the browser. Reports and logs become the investigation trail.

What this project does:

- `logs/automation.log` records framework actions.
- `reports/html/report.html` gives a pytest-html report.
- Failure screenshots are saved under `reports/screenshots/`.
- Playwright traces are saved under `reports/traces/` for failed UI tests.

Lead QA view:

A failed test without diagnostics is not automation; it is a support ticket waiting to happen.

## Step 9: CI Readiness

Why it happens:

Automation becomes valuable when it runs consistently outside a developer machine.

What this project does:

- `.github/workflows/playwright-python.yml` installs dependencies.
- It installs Playwright browsers.
- It creates the sample Excel suite.
- It runs pytest and uploads reports/logs.

Lead QA view:

CI is where framework design is tested for real. If setup is hidden on one laptop, the framework is not enterprise-ready yet.


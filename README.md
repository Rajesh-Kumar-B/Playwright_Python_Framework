# Playwright Python Enterprise Framework

This is a from-scratch, enterprise-style Playwright Python framework using pytest, Page Object Model, Excel-driven test execution, API tests, logging, screenshots, and HTML reporting.

## 1. Create and Activate Virtual Environment

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

## 2. Install Dependencies

```powershell
pip install -r requirements.txt
playwright install
```

## 3. Create Sample Excel Suite

```powershell
python tools/create_sample_excel.py
```

This creates:

```text
test_data/test_suite.xlsx
```

## 4. Run Tests

```powershell
pytest
```

Run only smoke tests:

```powershell
pytest -m smoke
```

Run with a specific environment and Excel sheet:

```powershell
pytest --env qa --suite Smoke
```

Run in parallel:

```powershell
pytest -n auto
```

## 5. Reports and Logs

Generated at runtime:

```text
reports/html/report.html
reports/screenshots/
reports/traces/
logs/automation.log
```

## Architecture

Read the architecture explanation here:

```text
docs/architecture.md
docs/learning-path.md
```

## Key Concepts for Selenium Engineers

Playwright still supports the same high-level design principles you know from Selenium:

- pytest remains the test runner.
- Page Object Model still keeps selectors and UI actions reusable.
- Fixtures replace setup/teardown boilerplate.
- Excel can control test data and execution.
- API tests can live beside UI tests in the same framework.

The main difference is that Playwright has stronger built-in waiting, browser context isolation, tracing, and modern locator APIs.

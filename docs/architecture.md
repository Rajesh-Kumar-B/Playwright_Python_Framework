# Playwright Python Enterprise Test Framework Architecture

## Architectural View

This framework uses pytest as the test orchestration layer and Playwright as the browser automation layer.

- `tests/` contains executable business scenarios.
- `pages/` contains Page Object Model classes for UI behavior.
- `framework/` contains reusable technical capabilities such as config, logging, API client, Excel reader, and assertions.
- `config/` contains environment-specific values.
- `test_data/` contains Excel-driven execution and test data.
- `reports/` and `logs/` are generated at runtime.

The main idea is separation of responsibility. Tests should read like business workflows. Page objects should know how to interact with screens. Framework utilities should handle cross-cutting concerns.

## Lead QA View

A scalable automation framework should answer these questions clearly:

- What is being tested?
- What data is being used?
- Which environment is under test?
- How do we debug failure?
- Can the suite run locally, in CI, and in parallel?
- Can a new QA engineer add a test without touching core framework code?

This project is structured so the answer to each question has one obvious place.

## Why Each Layer Exists

`tests/`

Tests are the specification layer. They should not contain raw selectors, browser setup, file parsing, or config loading. That keeps test intent readable.

`pages/`

Page objects hide UI mechanics. If a locator changes, you update the page object instead of every test.

`framework/config.py`

Configuration is centralized so the same suite can run against QA, stage, or production-like environments without code edits.

`framework/excel_reader.py`

Excel is used as an execution and data-control layer. A QA lead can turn test cases on or off, change test data, and group suites without editing Python code.

`framework/logger.py`

Logging gives a timeline of execution. This is essential when tests run unattended in CI.

`tests/conftest.py`

Pytest fixtures are the dependency-injection layer. They create browser, context, page, API client, settings, and Excel data only when tests need them.

## Execution Flow

1. Pytest starts and loads `tests/conftest.py`.
2. Settings are loaded from `.env`, CLI options, and `config/config.yaml`.
3. Playwright launches the selected browser.
4. Excel rows marked `Yes` are loaded from the selected sheet.
5. A test asks for `page`, `api_client`, or `test_case` fixtures.
6. The test calls page object methods.
7. Assertions validate UI/API outcomes.
8. On failure, screenshots are saved.
9. pytest-html produces an HTML report.

## Recommended Growth Path

Add new tests in this order:

1. Add or update the page object.
2. Add a row in Excel with a unique `test_id`.
3. Add a test using `@pytest.mark.test_id("...")`.
4. Keep selectors and reusable actions out of the test file.
5. Add API clients by domain, for example `clients/user_client.py`.


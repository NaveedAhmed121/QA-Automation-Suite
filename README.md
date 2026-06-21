# QA Automation Suite

A full-stack QA automation framework covering API and UI testing with CI/CD integration — built to demonstrate real-world quality engineering practices.

## Stack

| Tool | Purpose |
|------|---------|
| **pytest** | Test runner and assertion framework |
| **requests** | API layer testing |
| **Playwright** | Browser UI automation (headless Chromium) |
| **pytest-html** | HTML test reports |
| **GitHub Actions** | CI/CD — runs on every push and PR |

## Project Structure

```
qa-automation-suite/
├── .github/workflows/ci.yml   # GitHub Actions pipeline
├── tests/
│   ├── conftest.py            # Shared fixtures (API client, browser context)
│   ├── api/
│   │   └── test_jobs_api.py   # 18 API tests — CRUD, schema, edge cases
│   └── ui/
│       └── test_login_ui.py   # 10 UI tests — login flows, validation
├── docs/
│   └── test_plan.md           # Test strategy, scope, risk analysis
├── reports/
│   └── bug_report_template.md # Structured bug report format with example
├── requirements.txt
└── pytest.ini
```

## Test Coverage

### API Tests (`tests/api/`) — 18 tests
- Status code validation (200, 201, 404)
- Response schema enforcement (required fields, correct types)
- CRUD operations: GET, POST, PUT, PATCH, DELETE
- Query parameter filtering and pagination
- Edge cases: invalid IDs, string IDs, non-existent resources
- Performance: response time under 2 seconds

### UI Tests (`tests/ui/`) — 10 tests
- Happy path: successful login and redirect
- Negative: wrong password, wrong username, empty fields
- Session: logout flow and redirect
- Security: direct access to authenticated page without login
- Performance: page load under 3 seconds

## Running Locally

```bash
# Install dependencies
pip install -r requirements.txt
playwright install chromium

# Run all tests
pytest

# Run only API tests
pytest tests/api/ -m api -v

# Run only smoke tests (fast, ~30s)
pytest -m smoke -v

# Run full regression suite
pytest -m regression -v
```

HTML reports are saved to `reports/` after each run.

## CI/CD

GitHub Actions runs the full suite on every push and PR to `main`. Reports are uploaded as artifacts and retained for 30 days.

[![QA CI](https://github.com/NaveedAhmed121/qa-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/NaveedAhmed121/qa-automation-suite/actions)

## Sample Output

```
tests/api/test_jobs_api.py::test_get_all_jobs_returns_200 PASSED
tests/api/test_jobs_api.py::test_get_all_jobs_returns_list PASSED
tests/api/test_jobs_api.py::test_job_schema_has_required_fields PASSED
tests/api/test_jobs_api.py::test_get_nonexistent_job_returns_404 PASSED
tests/ui/test_login_ui.py::test_successful_login PASSED
tests/ui/test_login_ui.py::test_invalid_password_shows_error PASSED
...
28 passed in 12.43s
```

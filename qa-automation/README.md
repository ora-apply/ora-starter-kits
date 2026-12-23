# QA / API Test Automation Starter Kit

A small, realistic automated testing project that runs on Windows (also Mac/Linux).

It tests a **mini holiday-villa booking API** (`demo_api.py`) that runs locally on your
laptop, so no internet is needed. The API has the same kind of endpoints you test at work:
search and filters, item details, login, and bookings. (All villa names, prices and users are
made-up sample data.) A few extra tests run against the public demo API
[JSONPlaceholder](https://jsonplaceholder.typicode.com); they are skipped automatically when offline.

Tools: **Python + pytest + requests** (the code version of what you do in Postman), with an
HTML report from **pytest-html** and a pass/fail summary chart.

## What's in this folder

| File | What it is |
|---|---|
| `demo_api.py` | The local practice API (Python standard library only) |
| `conftest.py` | Starts the API automatically before the tests and records results |
| `tests/test_smoke.py` | 3 smoke tests (health check, JSON responses, unknown endpoint) |
| `tests/test_search.py` | 10 tests for search and filters, including invalid input (400) |
| `tests/test_villa_details.py` | 4 tests for villa details and 404 |
| `tests/test_login.py` | 5 tests for login (valid, wrong password, missing fields) |
| `tests/test_booking.py` | 12 tests for bookings (201, read back, double booking 409, validation 400, 404) |
| `tests/test_external_jsonplaceholder.py` | 5 tests against a public demo API (skipped offline) |
| `run_tests.py` | Runs everything and builds the reports |
| `pytest.ini`, `requirements.txt` | Settings and packages |
| `run_tests.bat` | Windows: double-click to run all tests |
| `output/` | `report.html`, `results.csv`, `test_summary_chart.png` |
| `WINDOWS_SETUP_FA.md` | Step-by-step Windows guide in Farsi, including GitHub upload |

## Quick start

```
pip install -r requirements.txt
python run_tests.py
```

## Test run on 23 Dec 2026

- Online: **39 tests, 39 passed, 0 failed, 0 skipped** (exit code 0).
- Simulated offline (network blocked): **34 passed, 5 skipped, 0 failed** - the external tests skip cleanly and the local tests still pass.
- Failure reporting checked: with 2 deliberately wrong assertions, the summary listed both failed tests, the chart showed 2 red failures, exit code 1. (Done on a copy; the kit itself is unchanged.)

# Playwright & API Testing

End-to-end UI automation and REST API testing using **Playwright** (Python) with a reusable API client — covering UI workflows and full CRUD API validation.

## Tech Stack
- Playwright 1.43 (Python)
- pytest + pytest-playwright
- Requests (API testing)
- pytest-html (HTML reports)

## Project Structure
```
tests/
├── test_login_ui.py     # Playwright UI tests (Page Object Model)
└── test_api.py          # REST API tests (CRUD coverage)
pages/
└── login_page.py        # Page Object for login
utils/
└── api_client.py        # Reusable REST API client
```

## How to Run
```bash
# Install dependencies
pip install -r requirements.txt
playwright install

# Run all tests
pytest tests/ --html=report.html

# Run only UI tests
pytest tests/test_login_ui.py --headed

# Run only API tests
pytest tests/test_api.py -v

# Run in headless mode (CI/CD)
pytest tests/ --browser chromium
```

## Key Features
- Page Object Model for clean UI test structure
- Reusable API client supporting GET, POST, PUT, DELETE
- Full CRUD API coverage with status code and response body validation
- HTML report generation
- CI/CD ready (headless by default)

## Author
Nalini — Sr. QA Engineer | Seattle, WA

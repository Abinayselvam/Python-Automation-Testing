# Python Playwright Automation Testing Framework

A Python-based test automation framework using **Playwright, Pytest, and Allure Reports** to automate UI testing, API testing, and integration testing.

The project demonstrates automated testing of web application functionality and REST API operations, including positive and negative test scenarios.

---

## 1. Project Overview

This framework covers three major testing areas:

- **UI Automation:** Automates browser interactions and validates web application functionality using Playwright.
- **API Automation:** Tests REST API endpoints, CRUD operations, authentication, and negative scenarios.
- **Integration Testing:** Validates API and UI availability within a combined test scenario.

The framework uses Pytest for test execution and Allure for test reporting.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13.16 | Programming language |
| Playwright | Browser and API automation |
| Pytest | Test execution framework |
| Allure Reports | Test reporting and visualization |
| Allure Pytest | Pytest integration with Allure |
| Chromium | Browser used for UI testing |
| PowerShell | Command-line execution |
| Git | Version control |

## 3. Application Under Test

This project uses publicly available demo applications.

| Application | Testing Purpose |
|---|---|
| The Internet | UI automation |
| Restful Booker | API automation |

**UI Application:** https://the-internet.herokuapp.com/

**API Application:** https://restful-booker.herokuapp.com/

These are demo applications. Test results depend on their availability and network connectivity.

## 4. Project Structure

```text
Python-Automation-Testing/
│
├── practice/
│   │
│   ├── API_Automation/
│   │   ├── framework/
│   │   │   └── booking_client.py
│   │   │
│   │   └── tests/
│   │       ├── test_booking_crud.py
│   │       └── test_booking_negative.py
│   │
│   ├── UI_Automation/
│   │   ├── pages/
│   │   │   └── login_page.py
│   │   │
│   │   └── tests/
│   │       ├── test_login.py
│   │       ├── test_elements.py
│   │       └── test_forms.py
│   │
│   ├── Integration_Tests/
│   │   └── test_api_ui_integration.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── test_data/
│   │   └── booking.json
│   │
│   ├── reports/
│   │   ├── allure-results/
│   │   └── allure-report/
│   │
│   ├── conftest.py
│   ├── pytest.ini
│   └── README.md
│
└── .venv/
```

*Note: This is the documented project layout based on the files used in the current automation work. Update it if your actual folder structure contains additional files.*

## 5. Prerequisites

Install the following before running the project:

- Python 3.13 or compatible version
- pip
- Git
- Playwright
- Pytest
- Allure Commandline
- Chromium browser

Verify Python and pip:

```powershell
python --version
pip --version
```

## 6. Project Setup

### Step 1: Clone the repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the project

```powershell
cd Python-Automation-Testing/practice
```

### Step 3: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 4: Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```powershell
python -m pip install pytest playwright pytest-playwright allure-pytest pytest-base-url
```

### Step 6: Install Chromium

```powershell
python -m playwright install chromium
```

### Step 7: Verify installations

```powershell
python -m pytest --version
python -m playwright --version
allure --version
```

Allure Commandline must be installed separately from the Python `allure-pytest` package.

## 7. Test Execution

Run commands from the `practice` directory with the virtual environment activated.

### Run all tests

```powershell
python -m pytest UI_Automation/tests API_Automation/tests Integration_Tests --clean-alluredir -v
```

### Run UI tests

```powershell
python -m pytest UI_Automation/tests -v
```

### Run API tests

```powershell
python -m pytest API_Automation/tests -v
```

### Run integration tests

```powershell
python -m pytest Integration_Tests -v
```

### Run individual test files

```powershell
python -m pytest UI_Automation/tests/test_login.py -v
```

```powershell
python -m pytest UI_Automation/tests/test_elements.py -v
```

```powershell
python -m pytest UI_Automation/tests/test_forms.py -v
```

```powershell
python -m pytest API_Automation/tests/test_booking_crud.py -v
```

```powershell
python -m pytest API_Automation/tests/test_booking_negative.py -v
```

### Run tests using markers

```powershell
python -m pytest -m api -v
```

```powershell
python -m pytest -m integration -v
```

```powershell
python -m pytest -m negative -v
```
## headed mood ui test
```powershell
 python -m pytest UI_Automation/tests/test_forms.py -v --headed   
```
## 8. Test Scenarios Covered

### A. UI Automation

**Login functionality**
- Verify login using valid credentials.
- Verify login rejection using invalid credentials.
- Verify successful logout.

**JavaScript dialogs**
- Accept JavaScript alert.
- Dismiss JavaScript confirmation.

**Web tables**
- Verify table row count.
- Find a specific record.
- Validate record details.

**Form elements**
- Select and deselect checkboxes.
- Select dropdown options.
- Add and remove dynamic elements.

### B. API Automation

**Booking CRUD operations**
- Retrieve all bookings.
- Create a new booking.
- Retrieve booking by ID.
- Update complete booking details using PUT.
- Partially update booking details using PATCH.
- Delete an existing booking.

**Negative API scenarios**
- Verify invalid booking ID returns 404.
- Verify invalid authentication credentials are rejected.
- Verify update without authentication is blocked.
- Verify delete without authentication is blocked.

### C. Integration Testing

- Verify Restful Booker API availability.
- Validate API response structure.
- Verify booking IDs in the API response.
- Verify demo UI availability.
- Validate the UI page title.

## 9. Allure Reporting

This framework integrates Allure Reports to generate detailed and readable test execution reports.

### Generate Allure results

Allure results are automatically generated when pytest runs because the following configuration is present in `pytest.ini`:

```ini
addopts =
    -v
    -ra
    --strict-markers
    --alluredir=reports/allure-results
```

### Generate the HTML report

```powershell
allure generate reports/allure-results --clean -o reports/allure-report
```

### Open the report

```powershell
allure open reports/allure-report
```

### Allure features used

- `@allure.feature` – Groups tests by functionality.
- `@allure.story` – Groups tests by scenario.
- `@allure.title` – Provides readable test names.
- `@allure.severity` – Defines test importance.
- `@allure.step` – Describes individual execution steps.

### Report sections

The generated report provides:

- Overview
- Categories
- Suites
- Behaviors
- Packages
- Graphs
- Timeline

**Important:** Run the complete test suite with `--clean-alluredir` before generating a final report. This ensures that the report contains fresh results from all test categories.

## 10. Latest Test Execution Results

The latest complete execution produced the following results:

| Test Category | Test Cases | Passed |
|---|---:|---:|
| API CRUD | 6 | 6 |
| API Negative | 4 | 4 |
| UI Login | 3 | 3 |
| UI Elements | 3 | 3 |
| UI Forms | 3 | 3 |
| Integration | 1 | 1 |
| **Total** | **20** | **20** |

**Latest execution summary:**

- Total test cases: 20
- Passed: 20
- Failed: 0
- Pass rate: 100%
- Execution time: 54.05 seconds

These results represent the latest verified execution, not a guarantee that future executions will have the same results.

## 11. Framework Design

### Page Object Model (POM)

The UI automation uses the Page Object Model approach.

Example:

```python
class LoginPage:

    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url

    def open_login(self):
        self.page.goto(f"{self.base_url}/login")

    def login(self, username, password):
        self.page.locator("#username").fill(username)
        self.page.locator("#password").fill(password)
        self.page.locator(
            "button[type='submit']"
        ).click()

    def logout(self):
        self.page.locator(
            "a[href='/logout']"
        ).click()
```

This approach separates page actions from test scenarios and improves code reusability.

### Shared Fixtures

Pytest fixtures in `conftest.py` provide reusable test setup and resources, including:

- API context
- UI base URL
- API client
- Authentication token
- Booking test data
- Created booking and cleanup

## 12. Future Enhancements

Potential improvements for the framework:

- Add more API validation and boundary-value scenarios.
- Add data-driven testing using JSON or CSV.
- Implement API response-time validation.
- Add screenshot and trace attachments for failed UI tests.
- Add environment-based configuration for QA, staging, and production.
- Implement cross-browser testing with Firefox and WebKit.
- Add CI/CD integration using GitHub Actions.
- Add test retry and parallel execution strategies.
- Add automated test execution and report publishing.

## 13. Author

**Project:** Python Playwright Automation Testing Framework

**Focus Areas:** UI Automation | API Automation | Integration Testing | Test Reporting

---

*This project is developed for learning and demonstrating practical QA automation skills using Python, Playwright, Pytest, and Allure.*

# LinkedIn – Web Application Automation Testing Using Selenium WebDriver

An academic software testing mini-project built with **Python 3**, **Selenium WebDriver 4**, **Pytest**, **Page Object Model (POM)**, and **external CSV-driven test data** to automate and validate core workflows of the real-world [LinkedIn](https://www.linkedin.com/) web application.

---

## 1. Software Requirements

- **Operating System:** Windows 10 / 11
- **Python:** Python 3.10+
- **Browser:** Google Chrome (latest stable)
- **Driver Management:** Selenium Manager (built into Selenium 4 — no manual `chromedriver.exe` download required)
- **Code Editor:** Visual Studio Code

---

## 2. Installation Instructions

1. Open a terminal inside the `LinkedIn_Automation_Testing` folder:
   ```powershell
   cd LinkedIn_Automation_Testing
   ```
2. (Optional) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install all required dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

---

## 3. Project Folder Structure

```text
LinkedIn_Automation_Testing/
├── config/
│   └── config.py
├── test_data/
│   ├── login_data.csv
│   ├── job_search_data.csv
│   ├── people_search_data.csv
│   ├── profile_data.csv
│   └── notifications_data.csv
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── home_page.py
│   ├── profile_page.py
│   ├── jobs_page.py
│   ├── people_search_page.py
│   └── notifications_page.py
├── tests/
│   ├── test_login.py
│   ├── test_profile.py
│   ├── test_job_search.py
│   ├── test_people_search.py
│   ├── test_notifications.py
│   └── test_logout.py
├── utilities/
│   ├── driver_factory.py
│   ├── csv_reader.py
│   ├── screenshot.py
│   ├── logger.py
│   ├── waits.py
│   ├── report_generator.py
│   └── doc_generator.py
├── reports/
│   ├── screenshots/
│   ├── test_report.html
│   ├── dashboard.html
│   └── execution_log.txt
├── documentation/
│   ├── project_documentation.docx
│   ├── test_cases.xlsx
│   └── test_execution_results.xlsx
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
├── README.md
└── run_tests.py
```

---

## 4. Configuring External Test Data

All URLs, search keywords, locations, expected messages, and credentials are stored in `test_data/*.csv`.

- **Guest / Public Tests (`TC01`, `TC02`, `TC03`, `TC07`, `TC08`, `TC09`):** Work out of the box without personal credentials.
- **Authenticated Tests (`TC04`, `TC05`, `TC06`, `TC10`, `TC11`, `TC12`):**
  - **Option A (Recommended — Manual Checkpoint):** Run pytest with `--manual-login`. Chrome will open the LinkedIn login page and wait up to 90 seconds for you to sign in manually (including any 2FA/CAPTCHA), then automatically execute the authenticated test modules.
  - **Option B (Authorized Test Account):** Replace `YOUR_AUTHORIZED_EMAIL` and `YOUR_AUTHORIZED_PASSWORD` in `test_data/login_data.csv` locally (never commit real credentials to Git).

> **Note on Security Controls:** This framework never bypasses CAPTCHA, OTP, MFA, or bot-detection checkpoints. If LinkedIn presents a security challenge, the test safely pauses or marks the case as `SKIPPED` with an honest explanation.

---

## 5. Running Tests & Generating Reports

### Run all test cases (standard pytest output)
```powershell
pytest -v
```

### Run all test cases and generate the self-contained Pytest HTML report
```powershell
pytest -v --html=reports/test_report.html --self-contained-html
```

### Run with manual login checkpoint for authenticated tests
```powershell
pytest -v --manual-login --html=reports/test_report.html --self-contained-html
```

### Run individual test modules
```powershell
pytest -v tests/test_login.py
pytest -v tests/test_job_search.py
pytest -v tests/test_profile.py --manual-login
pytest -v tests/test_people_search.py --manual-login
pytest -v tests/test_notifications.py --manual-login
pytest -v tests/test_logout.py --manual-login
```

### Run via the convenience runner
```powershell
python run_tests.py
```

---

## 6. Viewing Reports & Screenshots

- **Pytest HTML Report:** Open `reports/test_report.html` in any browser.
- **LinkedIn-Themed Executive Dashboard:** Open `reports/dashboard.html` in any browser (automatically regenerated after every pytest run from `reports/results.json`).
- **Screenshots:** Saved automatically in `reports/screenshots/` for executed tests and failures.
- **Execution Logs:** Saved in `reports/execution_log.txt`.
- **College Documentation:** Located in `documentation/project_documentation.docx`, `documentation/test_cases.xlsx`, and `documentation/test_execution_results.xlsx`.

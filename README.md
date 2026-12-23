# stam-open-handed

A software testing and full-stack web development repository containing two complementary mini-projects focused on **Selenium WebDriver 4** automation testing using **Python**, **Pytest**, **Page Object Model (POM)**, and **CSV-driven test data**:

1. **[LinkedIn_Automation_Testing](#1-linkedin_automation_testing)** — End-to-end automated testing framework targeting core workflows of the real-world [LinkedIn](https://www.linkedin.com/) web application.
2. **[ProConnect_Mini_Project](#2-proconnect_mini_project)** — A full-stack LinkedIn-inspired professional networking platform (**React + Vite + Tailwind CSS + Flask + SQLite**) paired with a **37-test-case** Selenium automation suite.

---

## Table of Contents

- [Repository Overview](#repository-overview)
- [Prerequisites](#prerequisites)
- [1. LinkedIn_Automation_Testing](#1-linkedin_automation_testing)
  - [Overview & Architecture](#overview--architecture)
  - [Folder Structure](#folder-structure)
  - [Installation](#installation)
  - [Test Data Configuration](#test-data-configuration)
  - [Running Tests](#running-tests)
  - [Reports & Documentation](#reports--documentation)
- [2. ProConnect_Mini_Project](#2-proconnect_mini_project)
  - [Tech Stack](#tech-stack)
  - [Folder Structure](#folder-structure-1)
  - [Installation & Startup](#installation--startup)
  - [Seeded Test Accounts](#seeded-test-accounts)
  - [Application Modules](#application-modules)
  - [Running the Selenium Test Suite (37 Test Cases)](#running-the-selenium-test-suite-37-test-cases)
  - [Reports & Documentation](#reports--documentation-1)
- [Security & Git Notes](#security--git-notes)

---

## Repository Overview

```text
stam-open-handed/
├── LinkedIn_Automation_Testing/   # Selenium + Pytest POM suite for LinkedIn
├── ProConnect_Mini_Project/       # Full-stack networking app + 37-case Selenium suite
├── .gitignore                     # Root ignore rules (node_modules, __pycache__, .env, etc.)
└── README.md
```

---

## Prerequisites

- **OS:** Windows 10 / 11 (commands below use PowerShell)
- **Python:** 3.10+
- **Node.js:** 18+ (required for `ProConnect_Mini_Project/frontend`)
- **Browser:** Google Chrome (latest stable)
- **WebDriver:** Managed automatically by **Selenium Manager** (built into Selenium 4 — no manual `chromedriver.exe` download needed)
- **Editor (optional):** Visual Studio Code

---

## 1. LinkedIn_Automation_Testing

### Overview & Architecture

An academic software testing mini-project built with **Python 3**, **Selenium WebDriver 4**, **Pytest**, **Page Object Model (POM)**, and **external CSV-driven test data** to automate and validate key LinkedIn workflows.

- **Key Dependencies:** `selenium>=4.20.0`, `pytest>=8.0.0`, `pytest-html>=4.1.1`, `openpyxl>=3.1.2`, `python-docx>=1.1.0`
- **Design Pattern:** Page Object Model (`pages/`) separated from test logic (`tests/`), test data (`test_data/`), and shared utilities (`utilities/`).
- **Safe Authentication Handling:** Never bypasses CAPTCHA, OTP, MFA, or bot-detection checkpoints. When a challenge appears, tests safely pause or mark the case as `SKIPPED`.

### Folder Structure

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
├── run_tests.py
├── .gitignore
└── README.md
```

### Installation

```powershell
cd LinkedIn_Automation_Testing

# Optional: create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install Python dependencies
pip install -r requirements.txt
```

### Test Data Configuration

All URLs, search keywords, locations, expected messages, and credentials live in `test_data/*.csv`.

- **Guest / Public Tests (`TC01`, `TC02`, `TC03`, `TC07`, `TC08`, `TC09`):** Work out of the box without personal credentials.
- **Authenticated Tests (`TC04`, `TC05`, `TC06`, `TC10`, `TC11`, `TC12`):**
  - **Option A (Recommended — Manual Login Checkpoint):** Run with `--manual-login`. Chrome opens the LinkedIn login page and waits up to 90 seconds for you to sign in manually (including any 2FA/CAPTCHA), then runs the authenticated tests.
  - **Option B (Authorized Test Account):** Replace `YOUR_AUTHORIZED_EMAIL` and `YOUR_AUTHORIZED_PASSWORD` in `test_data/login_data.csv` locally. Do **not** commit real credentials.

### Running Tests

```powershell
# Run all tests (standard output)
pytest -v

# Run all tests with self-contained HTML report
pytest -v --html=reports/test_report.html --self-contained-html

# Run with manual login checkpoint for authenticated tests
pytest -v --manual-login --html=reports/test_report.html --self-contained-html

# Run individual modules
pytest -v tests/test_login.py
pytest -v tests/test_job_search.py
pytest -v tests/test_profile.py --manual-login
pytest -v tests/test_people_search.py --manual-login
pytest -v tests/test_notifications.py --manual-login
pytest -v tests/test_logout.py --manual-login

# Or use the convenience runner
python run_tests.py
```

### Reports & Documentation

| Output | Path |
|---|---|
| Pytest HTML Report | `LinkedIn_Automation_Testing/reports/test_report.html` |
| Executive Dashboard | `LinkedIn_Automation_Testing/reports/dashboard.html` |
| Screenshots | `LinkedIn_Automation_Testing/reports/screenshots/` |
| Execution Log | `LinkedIn_Automation_Testing/reports/execution_log.txt` |
| Project Documentation | `LinkedIn_Automation_Testing/documentation/project_documentation.docx` |
| Test Cases Sheet | `LinkedIn_Automation_Testing/documentation/test_cases.xlsx` |
| Execution Results Sheet | `LinkedIn_Automation_Testing/documentation/test_execution_results.xlsx` |

---

## 2. ProConnect_Mini_Project

A full-stack **LinkedIn-inspired Professional Networking Platform** paired with a **37-test-case Selenium WebDriver 4 + Pytest + Page Object Model (POM)** automation framework.

### Tech Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React 18, Vite, Tailwind CSS 3, React Router 6, Axios, Lucide React |
| **Backend** | Python Flask 3, Flask-SQLAlchemy, Flask-JWT-Extended, Flask-CORS, Werkzeug |
| **Database** | SQLite (`ProConnect_Mini_Project/backend/database/proconnect.db`) |
| **Automation Testing** | Selenium WebDriver 4, Pytest 8, pytest-html, Requests, OpenPyXL, python-docx |

### Folder Structure

```text
ProConnect_Mini_Project/
├── backend/
│   ├── app/
│   ├── models/
│   │   └── models.py
│   ├── routes/
│   │   ├── admin_routes.py
│   │   ├── auth_routes.py
│   │   ├── feed_routes.py
│   │   ├── jobs_routes.py
│   │   ├── messaging_routes.py
│   │   ├── network_routes.py
│   │   ├── notifications_routes.py
│   │   └── profile_routes.py
│   ├── database/
│   │   ├── proconnect.db
│   │   └── seed.py
│   ├── config.py
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── api/client.js
│   │   ├── components/ (Logo.jsx, Navbar.jsx)
│   │   ├── context/AuthContext.jsx
│   │   ├── pages/
│   │   │   ├── LandingPage.jsx
│   │   │   ├── LoginPage.jsx
│   │   │   ├── RegisterPage.jsx
│   │   │   ├── HomeFeedPage.jsx
│   │   │   ├── ProfilePage.jsx
│   │   │   ├── NetworkPage.jsx
│   │   │   ├── JobsPage.jsx
│   │   │   ├── MessagingPage.jsx
│   │   │   ├── NotificationsPage.jsx
│   │   │   └── AdminDashboardPage.jsx
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── postcss.config.js
│   └── vite.config.js
├── selenium_testing/
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── register_page.py
│   │   ├── home_page.py
│   │   ├── profile_page.py
│   │   ├── network_page.py
│   │   ├── jobs_page.py
│   │   ├── messaging_page.py
│   │   ├── notifications_page.py
│   │   └── admin_page.py
│   ├── tests/
│   │   ├── test_auth.py
│   │   ├── test_feed.py
│   │   ├── test_profile.py
│   │   ├── test_network.py
│   │   ├── test_jobs.py
│   │   ├── test_messaging.py
│   │   ├── test_notifications.py
│   │   └── test_admin.py
│   ├── test_data/
│   │   ├── login_data.csv
│   │   ├── registration_data.csv
│   │   ├── post_data.csv
│   │   ├── profile_data.csv
│   │   ├── network_data.csv
│   │   ├── job_search_data.csv
│   │   └── messaging_data.csv
│   ├── utilities/
│   ├── reports/
│   │   ├── screenshots/
│   │   ├── test_report.html
│   │   └── dashboard.html
│   ├── conftest.py
│   ├── pytest.ini
│   └── requirements.txt
├── documentation/
│   ├── project_documentation.docx
│   ├── test_cases.xlsx
│   └── test_execution_results.xlsx
├── screenshots/
├── start_project.bat
└── README.md
```

### Installation & Startup

#### 1. Install Backend & Testing Dependencies

```powershell
cd ProConnect_Mini_Project\backend
pip install -r requirements.txt

cd ..\selenium_testing
pip install -r requirements.txt
```

#### 2. Install Frontend Dependencies

```powershell
cd ..\frontend
npm install
```

#### 3. Start Backend & Frontend

- **Option A (Windows Batch Script):** Double-click `ProConnect_Mini_Project\start_project.bat` (launches both servers in separate windows).
- **Option B (Two Terminals):**
  - **Backend (Flask):**
    ```powershell
    cd ProConnect_Mini_Project\backend
    python run.py
    ```
    Runs at `http://127.0.0.1:5000`
  - **Frontend (React + Vite):**
    ```powershell
    cd ProConnect_Mini_Project\frontend
    npm run dev
    ```
    Runs at `http://127.0.0.1:5173`

### Seeded Test Accounts

| Role | Email | Password |
|---|---|---|
| Admin | `admin@proconnect.local` | `Admin@123` |
| Member | `aarav@proconnect.local` | `Test@1234` |
| Member | `priya@proconnect.local` | `Test@1234` |
| Member | `rohan@proconnect.local` | `Test@1234` |
| Member | `sneha@proconnect.local` | `Test@1234` |

### Application Modules

- **Authentication:** Registration, JWT-based login, session handling, logout (`auth_routes.py`, `LoginPage.jsx`, `RegisterPage.jsx`)
- **Home Feed:** Creating posts and interacting with feed updates (`feed_routes.py`, `HomeFeedPage.jsx`)
- **User Profile:** Viewing and updating profile information (`profile_routes.py`, `ProfilePage.jsx`)
- **Network:** Searching people and managing connections (`network_routes.py`, `NetworkPage.jsx`)
- **Jobs:** Searching and interacting with job listings (`jobs_routes.py`, `JobsPage.jsx`)
- **Messaging:** Direct messaging between users (`messaging_routes.py`, `MessagingPage.jsx`)
- **Notifications:** Viewing user notifications (`notifications_routes.py`, `NotificationsPage.jsx`)
- **Admin Dashboard:** Administrative overview and management (`admin_routes.py`, `AdminDashboardPage.jsx`)

### Running the Selenium Test Suite (37 Test Cases)

Make sure both the Flask backend (`http://127.0.0.1:5000`) and Vite frontend (`http://127.0.0.1:5173`) are running first, then run:

```powershell
cd ProConnect_Mini_Project\selenium_testing
pytest -v --html=reports/test_report.html --self-contained-html
```

Run an individual module if needed (for example, auth tests):

```powershell
pytest -v tests/test_auth.py
```

### Reports & Documentation

| Output | Path |
|---|---|
| Pytest HTML Report | `ProConnect_Mini_Project/selenium_testing/reports/test_report.html` |
| Dark-Blue Executive Dashboard | `ProConnect_Mini_Project/selenium_testing/reports/dashboard.html` |
| Test Screenshots | `ProConnect_Mini_Project/selenium_testing/reports/screenshots/` and `ProConnect_Mini_Project/screenshots/` |
| Project Documentation | `ProConnect_Mini_Project/documentation/project_documentation.docx` |
| Test Cases Sheet | `ProConnect_Mini_Project/documentation/test_cases.xlsx` |
| Execution Results Sheet | `ProConnect_Mini_Project/documentation/test_execution_results.xlsx` |

---

## Security & Git Notes

- Root `.gitignore` excludes `node_modules/`, `__pycache__/`, `.pytest_cache/`, virtual environments (`venv/`, `.venv/`, `env/`), build outputs (`dist/`, `build/`), and `.env` files.
- Never commit personal LinkedIn credentials or secret keys to Git. Use `--manual-login` or local untracked overrides (`*.local.csv` / `.env`) instead.

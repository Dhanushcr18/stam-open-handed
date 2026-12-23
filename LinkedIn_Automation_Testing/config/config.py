"""Central configuration for the LinkedIn Selenium Automation Framework."""

import os
from pathlib import Path


# Base project directory (relative resolution so project is portable)
BASE_DIR = Path(__file__).resolve().parent.parent

# Directory paths
TEST_DATA_DIR = BASE_DIR / "test_data"
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
DOCUMENTATION_DIR = BASE_DIR / "documentation"

# Report & log file paths
EXECUTION_LOG_PATH = REPORTS_DIR / "execution_log.txt"
PYTEST_HTML_REPORT_PATH = REPORTS_DIR / "test_report.html"
DASHBOARD_HTML_PATH = REPORTS_DIR / "dashboard.html"
RESULTS_JSON_PATH = REPORTS_DIR / "results.json"

# External CSV test data files
LOGIN_DATA_CSV = TEST_DATA_DIR / "login_data.csv"
JOB_SEARCH_DATA_CSV = TEST_DATA_DIR / "job_search_data.csv"
PEOPLE_SEARCH_DATA_CSV = TEST_DATA_DIR / "people_search_data.csv"
PROFILE_DATA_CSV = TEST_DATA_DIR / "profile_data.csv"
NOTIFICATIONS_DATA_CSV = TEST_DATA_DIR / "notifications_data.csv"

# Browser & WebDriver configuration
DEFAULT_BROWSER = os.getenv("LINKEDIN_BROWSER", "chrome")
HEADLESS = os.getenv("LINKEDIN_HEADLESS", "false").lower() == "true"
IMPLICIT_WAIT_SECONDS = 0  # Keep 0 when using explicit WebDriverWait everywhere
EXPLICIT_WAIT_SECONDS = 15
PAGE_LOAD_TIMEOUT_SECONDS = 30
MANUAL_LOGIN_WAIT_SECONDS = int(os.getenv("LINKEDIN_MANUAL_LOGIN_WAIT", "90"))

# Ensure runtime directories exist
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
DOCUMENTATION_DIR.mkdir(parents=True, exist_ok=True)

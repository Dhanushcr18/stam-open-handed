"""Pytest configuration, fixtures, screenshot hooks, and result aggregation."""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import pytest

from config.config import (
    HEADLESS,
    LOGIN_DATA_CSV,
    REPORTS_DIR,
    RESULTS_JSON_PATH,
)
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utilities.csv_reader import get_row_by_test_id
from utilities.driver_factory import create_driver
from utilities.logger import get_logger
from utilities.report_generator import generate_dashboard
from utilities.screenshot import capture_screenshot

logger = get_logger("conftest")

_COLLECTED_RESULTS: List[Dict[str, Any]] = []
_SESSION_START: float = 0.0


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register custom CLI options for browser and manual login checkpoint."""
    parser.addoption(
        "--headless",
        action="store_true",
        default=HEADLESS,
        help="Run Chrome in headless mode.",
    )
    parser.addoption(
        "--manual-login",
        action="store_true",
        default=os.getenv("LINKEDIN_MANUAL_LOGIN", "false").lower() == "true",
        help="Pause at TC04 to allow manual login / 2FA verification in Chrome.",
    )


@pytest.fixture(scope="session")
def manual_login_enabled(request: pytest.FixtureRequest) -> bool:
    """Return True if manual login checkpoint mode is enabled."""
    return bool(request.config.getoption("--manual-login"))


@pytest.fixture(scope="function")
def driver(request: pytest.FixtureRequest):
    """Provide a fresh Chrome WebDriver per test and quit it cleanly afterward."""
    headless = bool(request.config.getoption("--headless"))
    drv = create_driver(headless=headless)
    yield drv
    logger.info("Closing WebDriver after test %s", request.node.name)
    drv.quit()


@pytest.fixture(scope="session")
def auth_driver(request: pytest.FixtureRequest):
    """Provide a shared authenticated Chrome WebDriver for post-login modules.

    Uses authorized credentials from ``login_data.csv`` if configured, or waits
    at a manual login checkpoint when ``--manual-login`` is passed. Skips
    honestly when neither is available so no fake PASS is ever produced.
    """
    manual_mode = bool(request.config.getoption("--manual-login"))
    headless = bool(request.config.getoption("--headless"))
    row = get_row_by_test_id(LOGIN_DATA_CSV, "TC04")
    if not row:
        pytest.skip("TC04 row missing in login_data.csv")

    username = row.get("username", "")
    password = row.get("password", "")
    has_real_creds = (
        username
        and password
        and "YOUR_AUTHORIZED" not in username
        and "YOUR_AUTHORIZED" not in password
    )

    if not has_real_creds and not manual_mode:
        pytest.skip(
            "Authorized LinkedIn credentials not set in test_data/login_data.csv "
            "and --manual-login was not enabled."
        )

    drv = create_driver(headless=headless)
    login_page = LoginPage(drv)
    home_page = HomePage(drv)

    try:
        login_page.open_url(row["login_url"])
        if has_real_creds:
            login_page.login(username, password)
            if login_page.is_security_checkpoint_present():
                if not headless:
                    logger.warning(
                        "LinkedIn presented a security checkpoint (CAPTCHA/OTP/MFA). "
                        "Please complete verification manually in the Chrome window..."
                    )
                    if not login_page.wait_for_manual_login_checkpoint():
                        pytest.skip("Manual security verification was not completed in time.")
                else:
                    pytest.skip(
                        "LinkedIn presented a security checkpoint/CAPTCHA in headless mode. "
                        "Re-run visibly (without --headless) to verify manually."
                    )
        else:
            logger.info("Please complete LinkedIn sign-in manually in the open browser...")
            if not login_page.wait_for_manual_login_checkpoint():
                pytest.skip("Manual login was not completed within the configured wait time.")

        if not home_page.is_authenticated(timeout=10):
            pytest.skip("Unable to establish an authenticated LinkedIn session.")

        yield drv
    finally:
        logger.info("Closing shared authenticated WebDriver session")
        drv.quit()


@pytest.fixture(scope="function")
def test_meta(request: pytest.FixtureRequest) -> Dict[str, str]:
    """Allow each test to attach Test ID, scenario, expected, and actual results."""
    meta = {
        "test_id": request.node.name,
        "scenario": request.node.name,
        "expected_result": "",
        "actual_result": "",
    }
    request.node._test_meta = meta
    return meta


def pytest_collection_modifyitems(items: List[pytest.Item]) -> None:
    """Ensure logout (TC12) runs last so shared auth_driver stays signed in for other modules."""
    non_logout = [item for item in items if "test_logout" not in item.nodeid]
    logout_items = [item for item in items if "test_logout" in item.nodeid]
    items[:] = non_logout + logout_items


def pytest_sessionstart(session: pytest.Session) -> None:
    """Reset per-session result tracking."""
    global _SESSION_START
    _SESSION_START = datetime.now().timestamp()
    _COLLECTED_RESULTS.clear()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Capture screenshots on execution and record test outcome metadata."""
    outcome = yield
    report = outcome.get_result()

    if report.when not in ("setup", "call"):
        return
    if report.when == "setup" and not (report.failed or report.skipped):
        return

    meta = getattr(item, "_test_meta", None) or {
        "test_id": item.name,
        "scenario": item.name,
        "expected_result": "",
        "actual_result": "",
    }

    drv = item.funcargs.get("driver") or item.funcargs.get("auth_driver")
    screenshot_rel = ""

    if report.failed:
        status = "FAIL"
        ss_path = capture_screenshot(drv, f"{meta['test_id']}_FAIL")
        if ss_path:
            screenshot_rel = Path("screenshots", ss_path.name).as_posix()
        actual = meta.get("actual_result") or str(report.longreprtext).splitlines()[-1]
    elif report.skipped:
        status = "SKIPPED"
        reason = ""
        if isinstance(report.longrepr, tuple) and len(report.longrepr) >= 3:
            reason = str(report.longrepr[2])
        actual = meta.get("actual_result") or reason or "Skipped"
    else:
        status = "PASS"
        ss_path = capture_screenshot(drv, f"{meta['test_id']}_PASS")
        if ss_path:
            screenshot_rel = Path("screenshots", ss_path.name).as_posix()
        actual = meta.get("actual_result") or "Verified successfully"

    _COLLECTED_RESULTS.append(
        {
            "test_id": meta.get("test_id", item.name),
            "scenario": meta.get("scenario", item.name),
            "status": status,
            "expected_result": meta.get("expected_result", ""),
            "actual_result": actual,
            "duration": round(float(getattr(report, "duration", 0.0)), 3),
            "screenshot": screenshot_rel,
        }
    )


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Persist actual execution results to JSON and render the HTML dashboard."""
    total_duration = max(0.0, datetime.now().timestamp() - _SESSION_START)
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_duration": round(total_duration, 3),
        "exit_status": exitstatus,
        "tests": _COLLECTED_RESULTS,
    }
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    generate_dashboard()

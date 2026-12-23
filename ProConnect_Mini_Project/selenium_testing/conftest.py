"""Pytest fixtures, screenshot hooks, and actual result reporting for ProConnect."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import pytest

from pages.login_page import LoginPage
from utilities.csv_reader import get_test_row
from utilities.driver_factory import create_driver
from utilities.logger import get_logger
from utilities.report_generator import generate_dashboard
from utilities.screenshot import capture_screenshot

logger = get_logger("conftest")
BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
RESULTS_JSON = REPORTS_DIR / "results.json"

_RESULTS: List[Dict[str, Any]] = []
_SESSION_START = 0.0


@pytest.fixture(scope="function")
def driver(request: pytest.FixtureRequest):
    """Launch visible Chrome WebDriver for each test and close cleanly."""
    drv = create_driver(headless=False)
    yield drv
    drv.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Authenticate as the standard member from login_data.csv (TC04)."""
    row = get_test_row("login_data.csv", "TC04")
    assert row is not None, "TC04 row missing in login_data.csv"
    lp = LoginPage(driver)
    lp.go_to_login(row["app_url"])
    lp.login(row["email"], row["password"])
    assert lp.is_logged_in(), "Failed to authenticate test user"
    return driver, row["app_url"]


@pytest.fixture(scope="function")
def test_meta(request: pytest.FixtureRequest) -> Dict[str, str]:
    meta = {
        "test_id": request.node.name,
        "scenario": request.node.name,
        "expected_result": "",
        "actual_result": "",
    }
    request.node._test_meta = meta
    return meta


def pytest_sessionstart(session: pytest.Session) -> None:
    global _SESSION_START
    _SESSION_START = datetime.now().timestamp()
    _RESULTS.clear()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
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
    drv = item.funcargs.get("driver")
    ss_rel = ""

    if report.failed:
        status = "FAIL"
        ss = capture_screenshot(drv, f"{meta['test_id']}_FAIL")
        if ss:
            ss_rel = Path("screenshots", ss.name).as_posix()
        actual = meta.get("actual_result") or str(report.longreprtext).splitlines()[-1]
    elif report.skipped:
        status = "SKIPPED"
        actual = meta.get("actual_result") or "Skipped"
    else:
        status = "PASS"
        ss = capture_screenshot(drv, f"{meta['test_id']}_PASS")
        if ss:
            ss_rel = Path("screenshots", ss.name).as_posix()
        actual = meta.get("actual_result") or "Verified successfully"

    _RESULTS.append(
        {
            "test_id": meta.get("test_id", item.name),
            "scenario": meta.get("scenario", item.name),
            "status": status,
            "expected_result": meta.get("expected_result", ""),
            "actual_result": actual,
            "duration": round(float(getattr(report, "duration", 0.0)), 3),
            "screenshot": ss_rel,
        }
    )


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    total_duration = max(0.0, datetime.now().timestamp() - _SESSION_START)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_JSON.write_text(
        json.dumps(
            {
                "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total_duration": round(total_duration, 3),
                "tests": _RESULTS,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    generate_dashboard()

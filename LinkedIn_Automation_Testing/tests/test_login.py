"""Module 1: Automated tests for LinkedIn public homepage and login flows (TC01-TC04)."""

import pytest

from config.config import LOGIN_DATA_CSV
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utilities.csv_reader import get_row_by_test_id
from utilities.logger import get_logger

logger = get_logger(__name__)


@pytest.mark.smoke
@pytest.mark.login
def test_tc01_open_linkedin_website(driver, test_meta):
    """TC01: Open LinkedIn website and verify it loads successfully."""
    row = get_row_by_test_id(LOGIN_DATA_CSV, "TC01")
    assert row is not None, "TC01 data row missing in login_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Open LinkedIn website"
    test_meta["expected_result"] = f"Website loads with title containing '{row['expected_message']}'"

    login_page = LoginPage(driver)
    login_page.open_public_site(row["website_url"])

    title = login_page.get_title()
    assert login_page.is_public_site_loaded(), f"LinkedIn did not load. Title: '{title}'"
    assert row["expected_message"].lower() in title.lower(), (
        f"Expected '{row['expected_message']}' in page title, got '{title}'"
    )
    test_meta["actual_result"] = f"Loaded '{title}' at {login_page.get_current_url()}"


@pytest.mark.smoke
@pytest.mark.login
def test_tc02_navigate_to_login_page(driver, test_meta):
    """TC02: Navigate from LinkedIn homepage to the login page."""
    row = get_row_by_test_id(LOGIN_DATA_CSV, "TC02")
    assert row is not None, "TC02 data row missing in login_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Navigate to login page"
    test_meta["expected_result"] = f"Login page appears ({row['expected_message']})"

    login_page = LoginPage(driver)
    login_page.open_public_site(row["website_url"])
    login_page.navigate_to_login_page(row["login_url"])

    assert login_page.is_login_page_displayed(), "Login username/password inputs not visible"
    test_meta["actual_result"] = f"Login form displayed at {login_page.get_current_url()}"


@pytest.mark.login
def test_tc03_invalid_login_validation(driver, test_meta):
    """TC03: Controlled invalid login attempt verifies validation error without repeated retries."""
    row = get_row_by_test_id(LOGIN_DATA_CSV, "TC03")
    assert row is not None, "TC03 data row missing in login_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Invalid login validation"
    test_meta["expected_result"] = f"Validation error or security checkpoint appears"

    login_page = LoginPage(driver)
    login_page.open_url(row["login_url"])
    assert login_page.is_login_page_displayed(), "Login page failed to display"

    login_page.login(row["username"], row["password"])

    if login_page.is_security_checkpoint_present():
        test_meta["actual_result"] = (
            "LinkedIn presented a security checkpoint/CAPTCHA; automation stopped safely without bypassing."
        )
        pytest.skip(test_meta["actual_result"])

    error_text = login_page.get_validation_error_message()
    home_page = HomePage(driver)
    assert not home_page.is_authenticated(timeout=3), "Invalid credentials unexpectedly authenticated"
    assert error_text, "Expected a validation error message on invalid login, but none was visible"

    test_meta["actual_result"] = f"Validation message displayed: '{error_text}'"


@pytest.mark.login
@pytest.mark.requires_auth
def test_tc04_authorized_user_login(auth_driver, test_meta):
    """TC04: Verify authorized user reaches authenticated LinkedIn feed."""
    row = get_row_by_test_id(LOGIN_DATA_CSV, "TC04")
    assert row is not None, "TC04 data row missing in login_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Authorized user login"
    test_meta["expected_result"] = f"User reaches authenticated page ({row['expected_message']})"

    home_page = HomePage(auth_driver)
    assert home_page.is_authenticated(), "Authenticated LinkedIn navigation/feed not detected"
    test_meta["actual_result"] = f"Authenticated session active at {home_page.get_current_url()}"

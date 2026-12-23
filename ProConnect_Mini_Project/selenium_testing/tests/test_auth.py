"""Authentication & Negative Validation Tests (TC01-TC06, TC34, TC35)."""

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from utilities.csv_reader import get_test_row


def test_tc01_open_website(driver, test_meta):
    row = get_test_row("login_data.csv", "TC01")
    test_meta.update({"test_id": "TC01", "scenario": "Open website", "expected_result": row["expected_result"]})

    lp = LoginPage(driver)
    lp.open_landing(row["app_url"])
    assert lp.is_visible(lp.HERO_HEADING), "Landing page hero heading not visible"
    assert row["expected_result"] in driver.title
    test_meta["actual_result"] = f"Loaded '{driver.title}' at {driver.current_url}"


def test_tc02_register_new_user(driver, test_meta):
    row = get_test_row("registration_data.csv", "TC02")
    test_meta.update({"test_id": "TC02", "scenario": "Register a new user", "expected_result": row["expected_result"]})

    rp = RegisterPage(driver)
    rp.go_to_register(row["app_url"])
    rp.register(row["full_name"], row["email"], row["password"], row["confirm_password"], row["headline"])
    assert rp.is_registered_to_feed(), "Newly registered user was not redirected to /feed"
    test_meta["actual_result"] = f"Registered '{row['email']}' and redirected to {driver.current_url}"


def test_tc03_register_invalid_email(driver, test_meta):
    row = get_test_row("registration_data.csv", "TC03")
    test_meta.update({"test_id": "TC03", "scenario": "Register with invalid email", "expected_result": row["expected_result"]})

    rp = RegisterPage(driver)
    rp.go_to_register(row["app_url"])
    rp.register(row["full_name"], row["email"], row["password"], row["confirm_password"], row["headline"])
    err = rp.get_error()
    assert row["expected_result"] in err, f"Expected '{row['expected_result']}', got '{err}'"
    test_meta["actual_result"] = f"Validation error shown: '{err}'"


def test_tc04_login_valid_credentials(driver, test_meta):
    row = get_test_row("login_data.csv", "TC04")
    test_meta.update({"test_id": "TC04", "scenario": "Login with valid credentials", "expected_result": row["expected_result"]})

    lp = LoginPage(driver)
    lp.go_to_login(row["app_url"])
    lp.login(row["email"], row["password"])
    assert lp.is_logged_in() and HomePage(driver).is_loaded()
    test_meta["actual_result"] = f"Authenticated '{row['email']}' at {driver.current_url}"


def test_tc05_login_invalid_credentials(driver, test_meta):
    row = get_test_row("login_data.csv", "TC05")
    test_meta.update({"test_id": "TC05", "scenario": "Login with invalid credentials", "expected_result": row["expected_result"]})

    lp = LoginPage(driver)
    lp.go_to_login(row["app_url"])
    lp.login(row["email"], row["password"])
    err = lp.get_error()
    assert row["expected_result"] in err
    test_meta["actual_result"] = f"Error displayed: '{err}'"


def test_tc06_logout_successfully(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("login_data.csv", "TC06")
    test_meta.update({"test_id": "TC06", "scenario": "Logout successfully", "expected_result": row["expected_result"]})

    lp = LoginPage(driver)
    assert lp.logout(), "Logout did not redirect to /login"
    assert lp.is_visible(lp.EMAIL_INPUT)
    test_meta["actual_result"] = f"Logged out cleanly; redirected to {driver.current_url}"


def test_tc34_submit_empty_registration_form(driver, test_meta):
    row = get_test_row("registration_data.csv", "TC34")
    test_meta.update({"test_id": "TC34", "scenario": "Submit empty registration form", "expected_result": row["expected_result"]})

    rp = RegisterPage(driver)
    rp.go_to_register(row["app_url"])
    rp.register("", "", "", "", "")
    err = rp.get_error()
    assert row["expected_result"] in err
    test_meta["actual_result"] = f"Empty form rejected: '{err}'"


def test_tc35_submit_invalid_login(driver, test_meta):
    row = get_test_row("login_data.csv", "TC35")
    test_meta.update({"test_id": "TC35", "scenario": "Submit invalid login", "expected_result": row["expected_result"]})

    lp = LoginPage(driver)
    lp.go_to_login(row["app_url"])
    lp.login(row["email"], row["password"])
    err = lp.get_error()
    assert row["expected_result"] in err
    test_meta["actual_result"] = f"Invalid login rejected: '{err}'"

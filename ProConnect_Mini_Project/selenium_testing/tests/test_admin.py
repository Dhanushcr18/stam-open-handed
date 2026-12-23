"""Admin Dashboard Tests (TC31-TC33)."""

from pages.admin_page import AdminPage
from pages.login_page import LoginPage
from utilities.csv_reader import get_test_row


def _login_as_admin(driver) -> AdminPage:
    row = get_test_row("login_data.csv", "TC31")
    lp = LoginPage(driver)
    lp.go_to_login(row["app_url"])
    lp.login(row["email"], row["password"])
    assert lp.is_logged_in()
    ap = AdminPage(driver)
    ap.open_admin_dashboard()
    return ap


def test_tc31_admin_login(driver, test_meta):
    row = get_test_row("login_data.csv", "TC31")
    test_meta.update({"test_id": "TC31", "scenario": "Admin login", "expected_result": row["expected_result"]})

    ap = _login_as_admin(driver)
    assert ap.is_visible(ap.TOTAL_USERS)
    test_meta["actual_result"] = f"Admin logged in; total users={ap.get_text(ap.TOTAL_USERS)}"


def test_tc32_view_users(driver, test_meta):
    test_meta.update({"test_id": "TC32", "scenario": "View users", "expected_result": "Registered users table visible"})

    ap = _login_as_admin(driver)
    table_text = ap.get_text(ap.USERS_TABLE)
    assert "aarav@proconnect.local" in table_text
    test_meta["actual_result"] = "Admin users table displays seeded and newly registered users"


def test_tc33_view_job_listings(driver, test_meta):
    test_meta.update({"test_id": "TC33", "scenario": "View job listings", "expected_result": "Job listings visible in admin"})

    ap = _login_as_admin(driver)
    jobs_text = ap.get_text(ap.JOBS_TABLE)
    assert "Python Developer" in jobs_text
    test_meta["actual_result"] = "Admin job listings table displays active jobs"

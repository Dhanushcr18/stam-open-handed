"""Module 6: Automated tests for LinkedIn Sign Out flow (TC12)."""

import pytest

from config.config import LOGIN_DATA_CSV
from pages.home_page import HomePage
from utilities.csv_reader import get_row_by_test_id


@pytest.mark.logout
@pytest.mark.requires_auth
def test_tc12_logout(auth_driver, test_meta):
    """TC12: Sign out from account menu and verify unauthenticated state."""
    row = get_row_by_test_id(LOGIN_DATA_CSV, "TC12")
    assert row is not None, "TC12 data row missing in login_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Logout"
    test_meta["expected_result"] = "User is logged out and unauthenticated state appears"

    home_page = HomePage(auth_driver)
    assert home_page.sign_out(), "Failed to sign out from LinkedIn account menu"
    test_meta["actual_result"] = f"Signed out successfully; redirected to {home_page.get_current_url()}"

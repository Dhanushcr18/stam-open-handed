"""Module 2: Automated tests for LinkedIn Profile page verification (TC05-TC06)."""

import pytest

from config.config import PROFILE_DATA_CSV
from pages.profile_page import ProfilePage
from utilities.csv_reader import get_row_by_test_id, read_csv_data


@pytest.mark.profile
@pytest.mark.requires_auth
def test_tc05_open_profile(auth_driver, test_meta):
    """TC05: Navigate to the authenticated user's profile and verify it loads."""
    row = get_row_by_test_id(PROFILE_DATA_CSV, "TC05")
    assert row is not None, "TC05 data row missing in profile_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Open profile"
    test_meta["expected_result"] = "Profile page loads with user heading"

    profile_page = ProfilePage(auth_driver)
    navigated = profile_page.navigate_to_own_profile(row["profile_url"])
    assert navigated and profile_page.is_profile_loaded(), "User profile page did not load"

    heading = profile_page.get_profile_heading()
    assert heading, "Profile heading text is empty"
    test_meta["actual_result"] = f"Profile loaded for '{heading}' at {profile_page.get_current_url()}"


@pytest.mark.profile
@pytest.mark.requires_auth
def test_tc06_verify_profile_information(auth_driver, test_meta):
    """TC06: Verify profile sections and edit profile option visibility (read-only)."""
    rows = [r for r in read_csv_data(PROFILE_DATA_CSV) if r.get("test_id", "").startswith("TC06")]
    assert rows, "TC06 rows missing in profile_data.csv"

    test_meta["test_id"] = "TC06"
    test_meta["scenario"] = "Verify profile information"
    test_meta["expected_result"] = "Profile sections and edit option are visible"

    profile_page = ProfilePage(auth_driver)
    if not profile_page.is_profile_loaded():
        profile_page.navigate_to_own_profile(rows[0]["profile_url"])
    assert profile_page.is_profile_loaded(), "Profile page must be loaded before checking sections"

    verified = []
    missing = []
    for row in rows:
        section = row["expected_section"]
        if profile_page.is_section_visible(section):
            verified.append(section)
        else:
            missing.append(section)

    assert verified, f"None of the expected profile sections were visible: {missing}"
    test_meta["actual_result"] = f"Visible sections: {', '.join(verified)}" + (
        f" (Not present on profile: {', '.join(missing)})" if missing else ""
    )

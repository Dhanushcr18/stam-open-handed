"""Profile Tests (TC07-TC10, TC36)."""

from pages.profile_page import ProfilePage
from utilities.csv_reader import get_test_row


def test_tc07_open_user_profile(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("profile_data.csv", "TC07")
    test_meta.update({"test_id": "TC07", "scenario": "Open user profile", "expected_result": row["expected_result"]})

    pp = ProfilePage(driver)
    pp.open_own_profile()
    name = pp.get_text(pp.FULLNAME)
    assert row["expected_result"] in name
    test_meta["actual_result"] = f"Opened profile for '{name}'"


def test_tc08_edit_profile_headline(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("profile_data.csv", "TC08")
    test_meta.update({"test_id": "TC08", "scenario": "Edit profile headline", "expected_result": row["expected_result"]})

    pp = ProfilePage(driver)
    pp.open_own_profile()
    pp.update_headline(row["new_headline"])
    assert row["expected_result"] in pp.get_text(pp.HEADLINE)
    test_meta["actual_result"] = f"Headline updated to '{pp.get_text(pp.HEADLINE)}'"


def test_tc09_update_user_skills(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("profile_data.csv", "TC09")
    test_meta.update({"test_id": "TC09", "scenario": "Update user skills", "expected_result": row["expected_result"]})

    pp = ProfilePage(driver)
    pp.open_own_profile()
    pp.add_skill(row["new_skill"])
    skills_text = pp.get_text(pp.SKILLS_LIST)
    assert row["expected_result"] in skills_text
    test_meta["actual_result"] = f"Skill '{row['new_skill']}' visible in skills list"


def test_tc10_verify_updated_profile_information(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("profile_data.csv", "TC10")
    test_meta.update({"test_id": "TC10", "scenario": "Verify updated profile information", "expected_result": row["expected_result"]})

    pp = ProfilePage(driver)
    pp.open_own_profile()
    driver.refresh()
    assert row["new_headline"] in pp.get_text(pp.HEADLINE)
    assert row["new_skill"] in pp.get_text(pp.SKILLS_LIST)
    test_meta["actual_result"] = "Persisted headline and skills verified after page reload"


def test_tc36_attempt_unauthorized_profile_editing(logged_in_driver, test_meta):
    driver, base_url = logged_in_driver
    row = get_test_row("profile_data.csv", "TC36")
    test_meta.update({"test_id": "TC36", "scenario": "Attempt unauthorized profile editing", "expected_result": row["expected_result"]})

    pp = ProfilePage(driver)
    pp.open_user_profile(base_url, row["other_user_id"])
    assert not pp.has_edit_button(), "Edit Profile button should not be visible for another user"
    test_meta["actual_result"] = "Edit Profile button is hidden on another user's profile"

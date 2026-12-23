"""Module 4: Automated tests for LinkedIn People Search (TC10)."""

import pytest

from config.config import PEOPLE_SEARCH_DATA_CSV
from pages.people_search_page import PeopleSearchPage
from utilities.csv_reader import get_row_by_test_id


@pytest.mark.people
@pytest.mark.requires_auth
def test_tc10_search_people(auth_driver, test_meta):
    """TC10: Search for people by keyword and verify profile names appear (read-only)."""
    row = get_row_by_test_id(PEOPLE_SEARCH_DATA_CSV, "TC10")
    assert row is not None, "TC10 data row missing in people_search_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Search people"
    test_meta["expected_result"] = row["expected_result"]

    people_page = PeopleSearchPage(auth_driver)
    people_page.search_people(row["search_url"], row["search_keyword"])
    people_page.apply_people_filter_if_available()

    assert people_page.has_people_results(), "No people search results displayed"
    names = people_page.get_visible_profile_names()
    assert names, "Profile names were not visible in people search results"

    test_meta["actual_result"] = (
        f"Found {len(names)} matching profiles (e.g. '{names[0]}')"
    )

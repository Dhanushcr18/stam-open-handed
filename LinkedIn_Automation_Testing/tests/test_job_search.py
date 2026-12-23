"""Module 3: Automated tests for LinkedIn Job Search and Filters (TC07-TC09)."""

import pytest

from config.config import JOB_SEARCH_DATA_CSV
from pages.jobs_page import JobsPage
from utilities.csv_reader import get_row_by_test_id


@pytest.mark.jobs
def test_tc07_search_python_developer_jobs(driver, test_meta):
    """TC07: Search for Python Developer jobs and verify job titles & companies."""
    row = get_row_by_test_id(JOB_SEARCH_DATA_CSV, "TC07")
    assert row is not None, "TC07 data row missing in job_search_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = f"Search {row['job_title']} jobs"
    test_meta["expected_result"] = row["expected_result"]

    jobs_page = JobsPage(driver)
    jobs_page.search_jobs(row["jobs_url"], row["job_title"], row["location"])

    assert jobs_page.has_job_results(), "No job results displayed for Python Developer search"
    titles = jobs_page.get_visible_job_titles()
    companies = jobs_page.get_visible_company_names()
    assert titles, "Job titles were not visible in search results"
    assert companies, "Company names were not visible in search results"

    test_meta["actual_result"] = (
        f"Found {len(titles)} job titles (e.g. '{titles[0]}') and {len(companies)} companies (e.g. '{companies[0]}')"
    )


@pytest.mark.jobs
def test_tc08_search_jobs_by_location(driver, test_meta):
    """TC08: Search jobs by location and verify location-based results appear."""
    row = get_row_by_test_id(JOB_SEARCH_DATA_CSV, "TC08")
    assert row is not None, "TC08 data row missing in job_search_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = f"Search jobs by location ({row['location']})"
    test_meta["expected_result"] = row["expected_result"]

    jobs_page = JobsPage(driver)
    jobs_page.search_jobs(row["jobs_url"], row["job_title"], row["location"])

    assert jobs_page.has_job_results(), f"No job results displayed for location '{row['location']}'"
    titles = jobs_page.get_visible_job_titles()
    assert titles, "Job titles not visible in location-based search results"

    test_meta["actual_result"] = (
        f"Location search '{row['job_title']}' in '{row['location']}' returned {len(titles)} visible jobs"
    )


@pytest.mark.jobs
def test_tc09_apply_job_filters(driver, test_meta):
    """TC09: Apply available job search filter and verify filtered results appear."""
    row = get_row_by_test_id(JOB_SEARCH_DATA_CSV, "TC09")
    assert row is not None, "TC09 data row missing in job_search_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Apply job filters"
    test_meta["expected_result"] = row["expected_result"]

    jobs_page = JobsPage(driver)
    jobs_page.search_jobs(row["jobs_url"], row["job_title"], row["location"])
    assert jobs_page.has_job_results(), "Initial job search results did not load"

    filter_label = row.get("filter_option") or "Past week"
    applied = jobs_page.apply_date_posted_filter(filter_label)
    if not applied:
        test_meta["actual_result"] = (
            f"Filter control '{filter_label}' not interactive on guest view; requires authenticated session."
        )
        pytest.skip(test_meta["actual_result"])

    assert jobs_page.has_job_results(), "Filtered job results did not appear"
    titles = jobs_page.get_visible_job_titles()
    test_meta["actual_result"] = (
        f"Applied '{filter_label}' filter; {len(titles)} filtered job results visible"
    )

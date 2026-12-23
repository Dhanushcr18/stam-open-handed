"""Jobs Board Tests (TC20-TC25, TC37)."""

from pages.jobs_page import JobsPage
from utilities.csv_reader import get_test_row


def test_tc20_open_jobs_page(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC20")
    test_meta.update({"test_id": "TC20", "scenario": "Open jobs page", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    assert row["expected_result"] in driver.page_source
    test_meta["actual_result"] = f"Jobs Board loaded with {len(jp.get_job_cards_texts())} listings"


def test_tc21_search_jobs_by_title(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC21")
    test_meta.update({"test_id": "TC21", "scenario": "Search jobs by title", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    jp.search_jobs(title=row["job_title"])
    cards = jp.get_job_cards_texts()
    assert cards and any(row["expected_result"] in c for c in cards)
    test_meta["actual_result"] = f"Found {len(cards)} job(s) matching '{row['job_title']}'"


def test_tc22_search_jobs_by_location(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC22")
    test_meta.update({"test_id": "TC22", "scenario": "Search jobs by location", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    jp.search_jobs(location=row["location"])
    cards = jp.get_job_cards_texts()
    assert cards and any(row["expected_result"] in c for c in cards)
    test_meta["actual_result"] = f"Found {len(cards)} job(s) in '{row['location']}'"


def test_tc23_open_job_details(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC23")
    test_meta.update({"test_id": "TC23", "scenario": "Open job details", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    jp.search_jobs(title=row["job_title"])
    jp.open_first_job_details()
    assert row["expected_result"] in jp.get_text(jp.DETAIL_PANEL)
    test_meta["actual_result"] = f"Opened job details for '{jp.get_text(jp.DETAIL_TITLE)}'"


def test_tc24_apply_for_job(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC24")
    test_meta.update({"test_id": "TC24", "scenario": "Apply for a job", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    jp.search_jobs(title=row["job_title"])
    jp.open_first_job_details()
    jp.apply_selected_job()
    jp.wait_until_applied()
    assert row["expected_result"] in jp.get_text(jp.APPLY_BTN)
    test_meta["actual_result"] = "Applied for job successfully; button shows 'Applied'"


def test_tc25_verify_job_application_status(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC25")
    test_meta.update({"test_id": "TC25", "scenario": "Verify job application status", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    jp.search_jobs(title=row["job_title"])
    jp.open_first_job_details()
    status_text = jp.get_text(jp.APP_STATUS)
    assert row["expected_result"] in status_text
    test_meta["actual_result"] = f"Verified '{status_text}'"


def test_tc37_apply_already_applied_job(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("job_search_data.csv", "TC37")
    test_meta.update({"test_id": "TC37", "scenario": "Apply for an already-applied job", "expected_result": row["expected_result"]})

    jp = JobsPage(driver)
    jp.open_jobs()
    jp.search_jobs(title=row["job_title"])
    jp.open_first_job_details()
    jp.apply_selected_job()
    err = jp.get_text(jp.ERROR_MSG)
    assert row["expected_result"] in err
    test_meta["actual_result"] = f"Duplicate application blocked: '{err}'"

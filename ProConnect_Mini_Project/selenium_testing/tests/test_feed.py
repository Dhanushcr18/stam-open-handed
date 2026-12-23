"""Home Feed Tests (TC11-TC15)."""

from pages.home_page import HomePage
from utilities.csv_reader import get_test_row


def test_tc11_create_post(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("post_data.csv", "TC11")
    test_meta.update({"test_id": "TC11", "scenario": "Create a post", "expected_result": row["expected_result"]})

    hp = HomePage(driver)
    hp.create_post(row["post_content"])
    post_id = hp.get_post_id_for_content(row["post_content"])
    assert post_id is not None
    test_meta["actual_result"] = f"Created post #{post_id}"


def test_tc12_verify_post_appears_in_feed(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("post_data.csv", "TC12")
    test_meta.update({"test_id": "TC12", "scenario": "Verify post appears in feed", "expected_result": row["expected_result"]})

    hp = HomePage(driver)
    driver.refresh()
    post_id = hp.get_post_id_for_content(row["post_content"])
    assert post_id is not None
    test_meta["actual_result"] = f"Post #{post_id} persisted and visible in feed after reload"


def test_tc13_like_post(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("post_data.csv", "TC13")
    test_meta.update({"test_id": "TC13", "scenario": "Like a post", "expected_result": row["expected_result"]})

    hp = HomePage(driver)
    post_id = hp.get_post_id_for_content(row["post_content"])
    assert post_id is not None
    label = hp.like_post(post_id)
    assert row["expected_result"] in label
    test_meta["actual_result"] = f"Like button updated to '{label}'"


def test_tc14_add_comment(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("post_data.csv", "TC14")
    test_meta.update({"test_id": "TC14", "scenario": "Add a comment", "expected_result": row["expected_result"]})

    hp = HomePage(driver)
    post_id = hp.get_post_id_for_content(row["post_content"])
    assert post_id is not None
    hp.add_comment(post_id, row["comment_text"])
    assert row["expected_result"] in driver.page_source
    test_meta["actual_result"] = f"Comment '{row['comment_text']}' added to post #{post_id}"


def test_tc15_delete_own_post(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("post_data.csv", "TC15")
    test_meta.update({"test_id": "TC15", "scenario": "Delete own post", "expected_result": row["expected_result"]})

    hp = HomePage(driver)
    hp.create_post(row["post_content"])
    post_id = hp.get_post_id_for_content(row["post_content"])
    assert post_id is not None
    hp.delete_post(post_id)
    driver.refresh()
    assert hp.get_post_id_for_content(row["post_content"]) is None
    test_meta["actual_result"] = f"Deleted post #{post_id} and verified removal"

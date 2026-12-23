"""My Network Tests (TC16-TC19)."""

from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.network_page import NetworkPage
from utilities.csv_reader import get_test_row
from utilities.waits import wait_visible


def test_tc16_search_users(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("network_data.csv", "TC16")
    test_meta.update({"test_id": "TC16", "scenario": "Search for users", "expected_result": row["expected_result"]})

    np = NetworkPage(driver)
    np.open_network()
    np.search_users(row["search_keyword"])
    uid = np.find_user_id_by_name(row["target_user_name"])
    assert uid is not None
    test_meta["actual_result"] = f"Found user '{row['target_user_name']}' (ID {uid})"


def test_tc17_send_connection_request(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("network_data.csv", "TC17")
    test_meta.update({"test_id": "TC17", "scenario": "Send connection request", "expected_result": row["expected_result"]})

    np = NetworkPage(driver)
    np.open_network()
    uid = np.find_user_id_by_name(row["target_user_name"])
    assert uid is not None
    np.send_connection_request(uid)
    status = np.get_connection_status(uid)
    assert row["expected_result"] in status
    test_meta["actual_result"] = f"Connection status for {row['target_user_name']}: '{status}'"


def test_tc18_accept_connection_request(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("network_data.csv", "TC18")
    test_meta.update({"test_id": "TC18", "scenario": "Accept connection request", "expected_result": row["expected_result"]})

    np = NetworkPage(driver)
    np.open_network()
    uid = np.find_user_id_by_name(row["target_user_name"])
    assert uid is not None
    np.accept_connection_request(uid)
    status = np.get_connection_status(uid)
    assert row["expected_result"] in status
    test_meta["actual_result"] = f"Accepted request; status is '{status}'"


def test_tc19_verify_connection_status(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("network_data.csv", "TC19")
    test_meta.update({"test_id": "TC19", "scenario": "Verify connection status", "expected_result": row["expected_result"]})

    np = NetworkPage(driver)
    np.open_network()
    uid = np.find_user_id_by_name(row["target_user_name"])
    assert uid is not None
    status = np.get_connection_status(uid)
    assert row["expected_result"] in status
    test_meta["actual_result"] = f"Verified persisted connection status '{status}' for {row['target_user_name']}"

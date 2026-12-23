"""Messaging Tests (TC26-TC28)."""

from pages.messaging_page import MessagingPage
from utilities.csv_reader import get_test_row


def test_tc26_open_messaging_page(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("messaging_data.csv", "TC26")
    test_meta.update({"test_id": "TC26", "scenario": "Open messaging page", "expected_result": row["expected_result"]})

    mp = MessagingPage(driver)
    mp.open_messaging()
    assert row["expected_result"] in driver.page_source
    test_meta["actual_result"] = "Messaging page loaded with conversation list"


def test_tc27_send_message(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("messaging_data.csv", "TC27")
    test_meta.update({"test_id": "TC27", "scenario": "Send a message", "expected_result": row["expected_result"]})

    mp = MessagingPage(driver)
    mp.open_messaging()
    mp.select_peer_by_name(row["peer_name"])
    mp.send_message(row["message_text"])
    assert row["expected_result"] in mp.get_messages_text()
    test_meta["actual_result"] = f"Sent message to {row['peer_name']}"


def test_tc28_verify_sent_message(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    row = get_test_row("messaging_data.csv", "TC28")
    test_meta.update({"test_id": "TC28", "scenario": "Verify sent message", "expected_result": row["expected_result"]})

    mp = MessagingPage(driver)
    mp.open_messaging()
    mp.select_peer_by_name(row["peer_name"])
    assert row["expected_result"] in mp.get_messages_text()
    test_meta["actual_result"] = f"Verified persisted message in conversation with {row['peer_name']}"

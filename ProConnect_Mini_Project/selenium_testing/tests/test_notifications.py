"""Notifications Tests (TC29-TC30)."""

from pages.login_page import LoginPage
from pages.notifications_page import NotificationsPage
from utilities.csv_reader import get_test_row


def test_tc29_open_notifications(logged_in_driver, test_meta):
    driver, _ = logged_in_driver
    test_meta.update({"test_id": "TC29", "scenario": "Open notifications", "expected_result": "Notifications list displayed"})

    np = NotificationsPage(driver)
    np.open_notifications()
    text = np.get_notifications_text()
    assert text
    test_meta["actual_result"] = "Notifications page loaded with notification items"


def test_tc30_verify_notification_after_connection_request(driver, test_meta):
    row = get_test_row("network_data.csv", "TC30")
    login_row = get_test_row("login_data.csv", "TC01")
    test_meta.update({
        "test_id": "TC30",
        "scenario": "Verify notification generated after a connection request",
        "expected_result": row["expected_result"],
    })

    lp = LoginPage(driver)
    lp.go_to_login(login_row["app_url"])
    lp.login(row["receiver_email"], row["receiver_password"])
    assert lp.is_logged_in()

    np = NotificationsPage(driver)
    np.open_notifications()
    text = np.get_notifications_text()
    assert row["expected_result"] in text
    test_meta["actual_result"] = f"Verified connection request notification for {row['receiver_email']}"

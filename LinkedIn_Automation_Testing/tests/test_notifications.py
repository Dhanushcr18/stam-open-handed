"""Module 5: Automated tests for LinkedIn Notifications page (TC11)."""

import pytest

from config.config import NOTIFICATIONS_DATA_CSV
from pages.notifications_page import NotificationsPage
from utilities.csv_reader import get_row_by_test_id


@pytest.mark.notifications
@pytest.mark.requires_auth
def test_tc11_open_notifications(auth_driver, test_meta):
    """TC11: Navigate to notifications page and verify notification elements load."""
    row = get_row_by_test_id(NOTIFICATIONS_DATA_CSV, "TC11")
    assert row is not None, "TC11 data row missing in notifications_data.csv"

    test_meta["test_id"] = row["test_id"]
    test_meta["scenario"] = "Open notifications"
    test_meta["expected_result"] = f"{row['expected_page']} loads with {row['expected_element']}"

    notif_page = NotificationsPage(auth_driver)
    notif_page.open_notifications(row["notifications_url"])

    assert notif_page.is_notifications_page_loaded(), "Notifications page did not load"
    assert notif_page.has_notification_elements(), "Notification elements not visible"

    items = notif_page.get_notification_texts()
    test_meta["actual_result"] = (
        f"Notifications page loaded with {len(items)} visible notification items"
    )

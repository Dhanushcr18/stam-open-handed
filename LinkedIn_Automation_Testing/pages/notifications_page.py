"""Page Object for the authenticated LinkedIn Notifications page."""

from typing import List

from selenium.webdriver.common.by import By

from config.config import EXPLICIT_WAIT_SECONDS
from pages.base_page import BasePage


class NotificationsPage(BasePage):
    """Encapsulates navigation and element verification on Notifications."""

    NOTIFICATION_CARDS = (
        By.CSS_SELECTOR,
        "article.nt-card, div.nt-card-list__item, section.nt-card-list",
    )
    EMPTY_STATE = (
        By.CSS_SELECTOR,
        "div.nt-empty-state, section[aria-label*='Notifications']",
    )
    MAIN_CONTAINER = (By.CSS_SELECTOR, "main, div.scaffold-layout__main")

    def open_notifications(self, notifications_url: str) -> None:
        """Navigate directly to LinkedIn Notifications."""
        self.open_url(notifications_url)

    def is_notifications_page_loaded(self) -> bool:
        """Verify that the notifications URL and main container are loaded."""
        return (
            "/notifications" in self.get_current_url().lower()
            and self.is_visible(self.MAIN_CONTAINER, timeout=EXPLICIT_WAIT_SECONDS)
        )

    def has_notification_elements(self) -> bool:
        """Return True if notification cards or empty-state container are visible."""
        return (
            self.find_first_visible(
                [self.NOTIFICATION_CARDS, self.EMPTY_STATE, self.MAIN_CONTAINER],
                timeout=EXPLICIT_WAIT_SECONDS,
            )
            is not None
        )

    def get_notification_texts(self) -> List[str]:
        """Return visible notification card summaries when available."""
        elements = self.find_elements_safe(self.NOTIFICATION_CARDS, timeout=5)
        return [el.text.strip() for el in elements if el.text.strip()]

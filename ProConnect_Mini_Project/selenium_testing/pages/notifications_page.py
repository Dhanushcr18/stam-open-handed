"""Page Object for ProConnect Notifications page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class NotificationsPage(BasePage):
    NAV_NOTIFICATIONS = (By.CSS_SELECTOR, "[data-testid='nav-notifications']")
    NOTIFICATIONS_PAGE = (By.CSS_SELECTOR, "[data-testid='notifications-page']")
    NOTIFICATIONS_LIST = (By.CSS_SELECTOR, "[data-testid='notifications-list']")

    def open_notifications(self) -> None:
        self.click(self.NAV_NOTIFICATIONS)
        self.is_visible(self.NOTIFICATIONS_PAGE, timeout=8)

    def get_notifications_text(self) -> str:
        return self.get_text(self.NOTIFICATIONS_LIST)

"""Page Object for ProConnect Admin Dashboard."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminPage(BasePage):
    NAV_ADMIN = (By.CSS_SELECTOR, "[data-testid='nav-admin']")
    ADMIN_PAGE = (By.CSS_SELECTOR, "[data-testid='admin-page']")
    TOTAL_USERS = (By.CSS_SELECTOR, "[data-testid='admin-total-users']")
    TOTAL_POSTS = (By.CSS_SELECTOR, "[data-testid='admin-total-posts']")
    TOTAL_JOBS = (By.CSS_SELECTOR, "[data-testid='admin-total-jobs']")
    USERS_TABLE = (By.CSS_SELECTOR, "[data-testid='admin-users-table']")
    JOBS_TABLE = (By.CSS_SELECTOR, "[data-testid='admin-jobs-table']")

    def open_admin_dashboard(self) -> None:
        self.click(self.NAV_ADMIN)
        self.is_visible(self.ADMIN_PAGE, timeout=8)

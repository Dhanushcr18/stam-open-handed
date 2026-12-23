"""Page Object for ProConnect Jobs page."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class JobsPage(BasePage):
    NAV_JOBS = (By.CSS_SELECTOR, "[data-testid='nav-jobs']")
    JOBS_PAGE = (By.CSS_SELECTOR, "[data-testid='jobs-page']")
    TITLE_INPUT = (By.CSS_SELECTOR, "[data-testid='job-search-title-input']")
    LOCATION_INPUT = (By.CSS_SELECTOR, "[data-testid='job-search-location-input']")
    SEARCH_SUBMIT = (By.CSS_SELECTOR, "[data-testid='job-search-submit']")
    JOB_CARDS = (By.CSS_SELECTOR, "[data-testid^='job-card-']")
    DETAIL_PANEL = (By.CSS_SELECTOR, "[data-testid='job-details-panel']")
    DETAIL_TITLE = (By.CSS_SELECTOR, "[data-testid='job-detail-title']")
    APPLY_BTN = (By.CSS_SELECTOR, "[data-testid='apply-job-btn']")
    APP_STATUS = (By.CSS_SELECTOR, "[data-testid='job-application-status']")
    ERROR_MSG = (By.CSS_SELECTOR, "[data-testid='job-error-msg']")

    def open_jobs(self) -> None:
        self.click(self.NAV_JOBS)
        self.is_visible(self.JOBS_PAGE, timeout=8)

    def search_jobs(self, title: str = "", location: str = "") -> None:
        self.type_text(self.TITLE_INPUT, title) if title else self.driver.find_element(*self.TITLE_INPUT).clear()
        self.type_text(self.LOCATION_INPUT, location) if location else self.driver.find_element(*self.LOCATION_INPUT).clear()
        self.click(self.SEARCH_SUBMIT)

    def get_job_cards_texts(self) -> list[str]:
        return [c.text for c in self.find_all_visible(self.JOB_CARDS, timeout=8)]

    def open_first_job_details(self) -> None:
        cards = self.find_all_visible(self.JOB_CARDS, timeout=8)
        assert cards, "No job cards found"
        cards[0].click()
        self.is_visible(self.DETAIL_PANEL, timeout=5)

    def apply_selected_job(self) -> None:
        self.click(self.APPLY_BTN)

    def wait_until_applied(self) -> None:
        WebDriverWait(self.driver, 8).until(
            EC.text_to_be_present_in_element(self.APPLY_BTN, "Applied")
        )

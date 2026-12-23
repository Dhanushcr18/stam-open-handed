"""Page Object for LinkedIn Jobs search and filtering."""

from typing import List
from urllib.parse import quote_plus

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from config.config import EXPLICIT_WAIT_SECONDS
from pages.base_page import BasePage


class JobsPage(BasePage):
    """Encapsulates job search, location search, and filter verification."""

    # Public & authenticated search inputs
    KEYWORDS_INPUT_PUBLIC = (By.CSS_SELECTOR, "input[name='keywords'], input[aria-label*='Search job titles']")
    LOCATION_INPUT_PUBLIC = (By.CSS_SELECTOR, "input[name='location'], input[aria-label*='Location']")
    KEYWORDS_INPUT_AUTH = (By.CSS_SELECTOR, "input.jobs-search-box__text-input[aria-label*='title']")
    LOCATION_INPUT_AUTH = (By.CSS_SELECTOR, "input.jobs-search-box__text-input[aria-label*='City']")

    # Job result cards (public + authenticated selectors)
    JOB_CARDS_PUBLIC = (By.CSS_SELECTOR, "ul.jobs-search__results-list li, div.base-search-card")
    JOB_CARDS_AUTH = (By.CSS_SELECTOR, "li.jobs-search-results__list-item, div.job-card-container")

    JOB_TITLES_PUBLIC = (By.CSS_SELECTOR, "h3.base-search-card__title")
    JOB_TITLES_AUTH = (By.CSS_SELECTOR, "a.job-card-list__title, a.job-card-container__link")

    COMPANY_NAMES_PUBLIC = (By.CSS_SELECTOR, "h4.base-search-card__subtitle")
    COMPANY_NAMES_AUTH = (By.CSS_SELECTOR, "span.job-card-container__primary-description, div.artdeco-entity-lockup__subtitle")

    # Filter & modal dismiss buttons
    CENTER_MODAL_DISMISS_BTN = (
        By.CSS_SELECTOR,
        "div.modal__overlay--visible button.modal__dismiss, button.modal__dismiss, section.modal button[aria-label*='Close']",
    )
    UPSELL_DISMISS_BTN = (By.CSS_SELECTOR, "button.cta-modal__dismiss-btn")
    NAV_JOBS_LINK = (By.CSS_SELECTOR, "a[href*='linkedin.com/jobs'], a[data-tracking-control-name*='jobs']")
    DATE_POSTED_FILTER_BTN = (
        By.CSS_SELECTOR,
        "button[aria-label*='Date posted'], button[data-tracking-control-name*='f_TPR'], button#searchFilter_timePostedRange",
    )
    PAST_WEEK_OPTION = (
        By.XPATH,
        "//label[contains(., 'Past week') or contains(., 'Past Week')] | //span[contains(., 'Past week')]",
    )
    SHOW_RESULTS_BTN = (
        By.CSS_SELECTOR,
        "button[data-tracking-control-name*='filter_submit'], button.artdeco-button--primary[aria-label*='Apply']",
    )

    def open_jobs_search(self, jobs_url: str, keyword: str, location: str) -> None:
        """Open LinkedIn Jobs search directly with query parameters for reliability."""
        separator = "&" if "?" in jobs_url else "?"
        target_url = (
            f"{jobs_url}{separator}keywords={quote_plus(keyword)}"
            f"&location={quote_plus(location)}"
        )
        self.open_url(target_url)

    def dismiss_guest_modal_if_present(self) -> None:
        """Close LinkedIn guest sign-in modal and app-upsell banner if visible."""
        for locator in (self.CENTER_MODAL_DISMISS_BTN, self.UPSELL_DISMISS_BTN):
            el = self.find_first_visible([locator], timeout=2)
            if el is not None:
                try:
                    el.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", el)

    def search_jobs(self, jobs_url: str, keyword: str, location: str) -> None:
        """Navigate to jobs search and submit keyword + location if needed."""
        self.open_jobs_search(jobs_url, keyword, location)
        self.dismiss_guest_modal_if_present()
        if not self.has_job_results(timeout=8):
            # If LinkedIn redirected guest /jobs/search to homepage, click Jobs nav first
            self.click_first_visible([self.NAV_JOBS_LINK], timeout=5)
            self.dismiss_guest_modal_if_present()
            kw_el = self.find_first_visible(
                [self.KEYWORDS_INPUT_PUBLIC, self.KEYWORDS_INPUT_AUTH], timeout=6
            )
            if kw_el:
                kw_el.clear()
                kw_el.send_keys(keyword)
                loc_el = self.find_first_visible(
                    [self.LOCATION_INPUT_PUBLIC, self.LOCATION_INPUT_AUTH], timeout=4
                )
                if loc_el:
                    loc_el.clear()
                    loc_el.send_keys(location)
                    loc_el.send_keys(Keys.ENTER)
            self.dismiss_guest_modal_if_present()

    def has_job_results(self, timeout: int = EXPLICIT_WAIT_SECONDS) -> bool:
        """Return True if at least one job card is visible."""
        card = self.find_first_visible(
            [self.JOB_CARDS_PUBLIC, self.JOB_CARDS_AUTH], timeout=timeout
        )
        return card is not None

    def get_visible_job_titles(self) -> List[str]:
        """Return visible job titles from the search results list."""
        for locator in (self.JOB_TITLES_PUBLIC, self.JOB_TITLES_AUTH):
            elements = self.find_elements_safe(locator, timeout=5)
            titles = [el.text.strip() for el in elements if el.text.strip()]
            if titles:
                return titles
        return []

    def get_visible_company_names(self) -> List[str]:
        """Return visible company names from the search results list."""
        for locator in (self.COMPANY_NAMES_PUBLIC, self.COMPANY_NAMES_AUTH):
            elements = self.find_elements_safe(locator, timeout=5)
            companies = [el.text.strip() for el in elements if el.text.strip()]
            if companies:
                return companies
        return []

    def apply_date_posted_filter(self, filter_label: str = "Past week") -> bool:
        """Attempt to apply a Date Posted filter on the jobs search results."""
        self.dismiss_guest_modal_if_present()
        if not self.click_first_visible([self.DATE_POSTED_FILTER_BTN], timeout=6):
            return False

        option_locator = (
            By.XPATH,
            f"//label[contains(., '{filter_label}')] | //span[contains(., '{filter_label}')]",
        )
        if not self.click_first_visible([option_locator, self.PAST_WEEK_OPTION], timeout=5):
            return False

        # Public LinkedIn sometimes auto-applies or uses a Done/Apply button
        self.click_first_visible([self.SHOW_RESULTS_BTN], timeout=3)
        return True

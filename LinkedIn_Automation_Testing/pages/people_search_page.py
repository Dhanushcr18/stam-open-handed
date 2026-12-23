"""Page Object for LinkedIn People Search."""

from typing import List
from urllib.parse import quote_plus

from selenium.webdriver.common.by import By

from config.config import EXPLICIT_WAIT_SECONDS
from pages.base_page import BasePage


class PeopleSearchPage(BasePage):
    """Encapsulates people search queries, filters, and result verification."""

    PEOPLE_FILTER_PILL = (
        By.XPATH,
        "//button[normalize-space(.)='People' or contains(@aria-label, 'People')]",
    )
    RESULT_CARDS = (
        By.CSS_SELECTOR,
        "li.reusable-search__result-container, div.entity-result__item, div[data-view-name='search-entity-result-universal-template']",
    )
    PROFILE_NAMES = (
        By.CSS_SELECTOR,
        "span.entity-result__title-text a span[aria-hidden='true'], span.entity-result__title-text a, div.t-roman.t-sans a",
    )

    def search_people(self, search_url: str, keyword: str) -> None:
        """Navigate to LinkedIn People search for ``keyword``."""
        separator = "&" if "?" in search_url else "?"
        self.open_url(f"{search_url}{separator}keywords={quote_plus(keyword)}")

    def apply_people_filter_if_available(self) -> bool:
        """Click the 'People' filter pill if visible."""
        return self.click_first_visible([self.PEOPLE_FILTER_PILL], timeout=5)

    def has_people_results(self, timeout: int = EXPLICIT_WAIT_SECONDS) -> bool:
        """Return True if people search result containers are visible."""
        return self.find_first_visible([self.RESULT_CARDS], timeout=timeout) is not None

    def get_visible_profile_names(self) -> List[str]:
        """Return visible profile names from people search results."""
        elements = self.find_elements_safe(self.PROFILE_NAMES, timeout=6)
        return [el.text.strip() for el in elements if el.text.strip()]

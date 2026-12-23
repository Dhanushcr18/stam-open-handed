"""Page Object for the authenticated LinkedIn Home / Feed and global navigation."""

from selenium.webdriver.common.by import By

from config.config import EXPLICIT_WAIT_SECONDS
from pages.base_page import BasePage
from utilities.waits import wait_for_url_contains


class HomePage(BasePage):
    """Encapsulates authenticated navigation bar, feed verification, and sign-out."""

    GLOBAL_NAV = (By.ID, "global-nav")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input.search-global-typeahead__input, input[placeholder*='Search']")
    NAV_JOBS = (By.CSS_SELECTOR, "a[href*='/jobs'], a[data-test-app-aware-link][href*='jobs']")
    NAV_NOTIFICATIONS = (By.CSS_SELECTOR, "a[href*='/notifications']")
    ME_MENU_BUTTON = (By.CSS_SELECTOR, "button.global-nav__primary-link-me-menu-trigger, button[aria-label*='Me']")
    SIGN_OUT_LINK = (By.CSS_SELECTOR, "a[href*='/m/logout'], a.global-nav__secondary-link[href*='logout']")
    PROFILE_NAV_LINK = (By.CSS_SELECTOR, "a[href*='/in/'].ember-view, a.feed-identity-module__member-profile-link")

    def is_authenticated(self, timeout: int = EXPLICIT_WAIT_SECONDS) -> bool:
        """Verify that the user is on an authenticated LinkedIn page."""
        url = self.get_current_url().lower()
        if "/feed" in url:
            return True
        return self.find_first_visible(
            [self.GLOBAL_NAV, self.ME_MENU_BUTTON], timeout=timeout
        ) is not None

    def open_me_menu(self) -> bool:
        """Open the 'Me' account dropdown menu in the global navigation bar."""
        return self.click_first_visible([self.ME_MENU_BUTTON], timeout=EXPLICIT_WAIT_SECONDS)

    def sign_out(self) -> bool:
        """Click 'Me' menu and select 'Sign Out', then verify unauthenticated redirect."""
        if not self.open_me_menu():
            return False
        clicked = self.click_first_visible([self.SIGN_OUT_LINK], timeout=EXPLICIT_WAIT_SECONDS)
        if not clicked:
            return False
        return (
            wait_for_url_contains(self.driver, "linkedin.com", timeout=EXPLICIT_WAIT_SECONDS)
            and not self.is_authenticated(timeout=3)
        )

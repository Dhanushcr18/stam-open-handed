"""Page Object for the authenticated LinkedIn User Profile page."""

from selenium.webdriver.common.by import By

from config.config import EXPLICIT_WAIT_SECONDS
from pages.base_page import BasePage
from utilities.waits import wait_for_url_contains


class ProfilePage(BasePage):
    """Encapsulates profile navigation and section visibility verification."""

    ME_MENU_BUTTON = (By.CSS_SELECTOR, "button.global-nav__primary-link-me-menu-trigger, button[aria-label*='Me']")
    VIEW_PROFILE_LINK = (By.CSS_SELECTOR, "a[href*='/in/'].artdeco-button, a.global-nav__secondary-link[href*='/in/']")
    FEED_PROFILE_LINK = (By.CSS_SELECTOR, "a[href*='/in/']")

    PROFILE_HEADING = (By.CSS_SELECTOR, "h1.text-heading-xlarge, main h1")
    PROFILE_SUBHEADING = (By.CSS_SELECTOR, "div.text-body-medium.break-words")
    EDIT_PROFILE_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label*='Edit intro'], a[href*='/edit/intro'], button[aria-label*='Edit']",
    )

    SECTION_LOCATORS = {
        "Profile Header": [PROFILE_HEADING],
        "About": [(By.ID, "about"), (By.XPATH, "//section[.//span[contains(., 'About')]]")],
        "Experience": [(By.ID, "experience"), (By.XPATH, "//section[.//span[contains(., 'Experience')]]")],
        "Education": [(By.ID, "education"), (By.XPATH, "//section[.//span[contains(., 'Education')]]")],
        "Edit Profile Option": [EDIT_PROFILE_BUTTON],
    }

    def navigate_to_own_profile(self, fallback_profile_url: str = "https://www.linkedin.com/in/") -> bool:
        """Navigate to the authenticated user's own profile page."""
        if self.click_first_visible([self.ME_MENU_BUTTON], timeout=5):
            if self.click_first_visible([self.VIEW_PROFILE_LINK], timeout=5):
                return wait_for_url_contains(self.driver, "/in/", timeout=EXPLICIT_WAIT_SECONDS)

        if self.click_first_visible([self.FEED_PROFILE_LINK], timeout=5):
            return wait_for_url_contains(self.driver, "/in/", timeout=EXPLICIT_WAIT_SECONDS)

        self.open_url(fallback_profile_url)
        return "/in/" in self.get_current_url().lower()

    def is_profile_loaded(self) -> bool:
        """Verify that the profile URL and main heading are loaded."""
        return (
            "/in/" in self.get_current_url().lower()
            and self.is_visible(self.PROFILE_HEADING, timeout=EXPLICIT_WAIT_SECONDS)
        )

    def get_profile_heading(self) -> str:
        """Return the displayed profile owner name."""
        return self.get_text(self.PROFILE_HEADING)

    def is_section_visible(self, section_name: str) -> bool:
        """Check whether a named profile section or edit button is visible."""
        locators = self.SECTION_LOCATORS.get(section_name)
        if not locators:
            locators = [
                (By.XPATH, f"//section[.//*[contains(normalize-space(.), '{section_name}')]]")
            ]
        element = self.find_first_visible(locators, timeout=EXPLICIT_WAIT_SECONDS)
        return element is not None

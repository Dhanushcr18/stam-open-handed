"""Page Object for ProConnect Profile page."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class ProfilePage(BasePage):
    NAV_PROFILE = (By.CSS_SELECTOR, "[data-testid='nav-profile']")
    PROFILE_PAGE = (By.CSS_SELECTOR, "[data-testid='profile-page']")
    FULLNAME = (By.CSS_SELECTOR, "[data-testid='profile-fullname']")
    HEADLINE = (By.CSS_SELECTOR, "[data-testid='profile-headline']")
    EDIT_BTN = (By.CSS_SELECTOR, "[data-testid='edit-profile-btn']")
    EDIT_HEADLINE_INPUT = (By.CSS_SELECTOR, "[data-testid='edit-headline-input']")
    SAVE_PROFILE_BTN = (By.CSS_SELECTOR, "[data-testid='save-profile-btn']")
    ADD_SKILL_INPUT = (By.CSS_SELECTOR, "[data-testid='add-skill-input']")
    ADD_SKILL_BTN = (By.CSS_SELECTOR, "[data-testid='add-skill-submit']")
    SKILLS_LIST = (By.CSS_SELECTOR, "[data-testid='skills-list']")

    def open_own_profile(self) -> None:
        self.click(self.NAV_PROFILE)
        self.is_visible(self.PROFILE_PAGE, timeout=8)

    def open_user_profile(self, base_url: str, user_id: str) -> None:
        self.open(f"{base_url.rstrip('/')}/profile/{user_id}")
        self.is_visible(self.PROFILE_PAGE, timeout=8)

    def update_headline(self, new_headline: str) -> None:
        self.click(self.EDIT_BTN)
        self.type_text(self.EDIT_HEADLINE_INPUT, new_headline)
        self.click(self.SAVE_PROFILE_BTN)

    def add_skill(self, skill_name: str) -> None:
        self.type_text(self.ADD_SKILL_INPUT, skill_name)
        self.click(self.ADD_SKILL_BTN)
        WebDriverWait(self.driver, 8).until(
            lambda d: skill_name in d.find_element(*self.SKILLS_LIST).text
        )

    def has_edit_button(self) -> bool:
        return self.is_visible(self.EDIT_BTN, timeout=3)

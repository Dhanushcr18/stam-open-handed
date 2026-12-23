"""Page Object for ProConnect Registration page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.waits import wait_url_contains


class RegisterPage(BasePage):
    FULLNAME_INPUT = (By.CSS_SELECTOR, "[data-testid='register-fullname']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-testid='register-email']")
    HEADLINE_INPUT = (By.CSS_SELECTOR, "[data-testid='register-headline']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-testid='register-password']")
    CONFIRM_INPUT = (By.CSS_SELECTOR, "[data-testid='register-confirm-password']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "[data-testid='register-submit']")
    ERROR_BOX = (By.CSS_SELECTOR, "[data-testid='register-error']")

    def go_to_register(self, base_url: str) -> None:
        self.open(f"{base_url.rstrip('/')}/register")

    def register(self, full_name: str, email: str, password: str, confirm_password: str, headline: str = "") -> None:
        if full_name:
            self.type_text(self.FULLNAME_INPUT, full_name)
        if email:
            self.type_text(self.EMAIL_INPUT, email)
        if headline:
            self.type_text(self.HEADLINE_INPUT, headline)
        if password:
            self.type_text(self.PASSWORD_INPUT, password)
        if confirm_password:
            self.type_text(self.CONFIRM_INPUT, confirm_password)
        self.click(self.SUBMIT_BTN)

    def is_registered_to_feed(self) -> bool:
        return wait_url_contains(self.driver, "/feed", timeout=8)

    def get_error(self) -> str:
        return self.get_text(self.ERROR_BOX)

"""Page Object for ProConnect Landing & Login pages."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.waits import wait_url_contains


class LoginPage(BasePage):
    HERO_HEADING = (By.CSS_SELECTOR, "[data-testid='hero-heading']")
    NAV_LOGIN_BTN = (By.CSS_SELECTOR, "[data-testid='landing-nav-login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-testid='login-email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-testid='login-password']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "[data-testid='login-submit']")
    ERROR_BOX = (By.CSS_SELECTOR, "[data-testid='login-error']")
    NAV_LOGOUT_BTN = (By.CSS_SELECTOR, "[data-testid='nav-logout']")

    def open_landing(self, base_url: str) -> None:
        self.open(base_url)

    def go_to_login(self, base_url: str) -> None:
        self.open(f"{base_url.rstrip('/')}/login")

    def login(self, email: str, password: str) -> None:
        if email:
            self.type_text(self.EMAIL_INPUT, email)
        if password:
            self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BTN)

    def is_logged_in(self) -> bool:
        return wait_url_contains(self.driver, "/feed", timeout=8) or self.is_visible(self.NAV_LOGOUT_BTN, timeout=4)

    def get_error(self) -> str:
        return self.get_text(self.ERROR_BOX)

    def logout(self) -> bool:
        self.click(self.NAV_LOGOUT_BTN)
        return wait_url_contains(self.driver, "/login", timeout=8)

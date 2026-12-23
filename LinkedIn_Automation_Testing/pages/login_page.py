"""Page Object for LinkedIn public landing and login pages."""

from selenium.webdriver.common.by import By

from config.config import EXPLICIT_WAIT_SECONDS, MANUAL_LOGIN_WAIT_SECONDS
from pages.base_page import BasePage
from utilities.waits import wait_for_url_contains


class LoginPage(BasePage):
    """Encapsulates locators and actions for LinkedIn sign-in flows."""

    # Public landing page locators
    PUBLIC_NAV_SIGN_IN = (By.CSS_SELECTOR, "a[data-tracking-control-name='guest_homepage-basic_nav-header-signin']")
    PUBLIC_SIGN_IN_FALLBACK = (By.CSS_SELECTOR, "a.nav__button-secondary, a[href*='/login']")
    PUBLIC_LOGO = (By.CSS_SELECTOR, "a[aria-label='LinkedIn'], .nav__logo-link, icon[data-test-id='nav-logo']")

    # Login page locators (combined CSS selectors for single-query speed)
    USERNAME_INPUT = (
        By.CSS_SELECTOR,
        "#username, input[name='session_key'], input[type='email'], input[autocomplete='username'], input[aria-label*='Email or phone']",
    )
    USERNAME_INPUTS = [USERNAME_INPUT]
    PASSWORD_INPUT = (
        By.CSS_SELECTOR,
        "#password, input[name='session_password'], input[type='password'], input[aria-label*='Password']",
    )
    PASSWORD_INPUTS = [PASSWORD_INPUT]
    SUBMIT_BUTTONS = [
        (By.CSS_SELECTOR, "button[data-litms-control-urn='login-submit']"),
        (By.CSS_SELECTOR, "button[aria-label='Sign in']"),
        (By.XPATH, "//button[normalize-space(.)='Sign in']"),
        (By.CSS_SELECTOR, "form button[type='submit']"),
    ]
    LOGIN_HEADING = (By.CSS_SELECTOR, "h1.header__content__heading, h1")

    # Validation & security checkpoint locators
    ERROR_FOR_PASSWORD = (By.ID, "error-for-password")
    ERROR_FOR_USERNAME = (By.ID, "error-for-username")
    ALERT_ERROR = (
        By.CSS_SELECTOR,
        "[role='alert'], .form__label--error, [id*='error-for'], [data-test-id*='error']",
    )
    VALIDATION_TEXT_FALLBACK = (
        By.XPATH,
        "//*[contains(normalize-space(text()), 'Wrong email or password') or contains(normalize-space(text()), 'Please enter a valid')]",
    )
    SECURITY_CHALLENGE_INDICATORS = (
        "checkpoint/challenge",
        "checkpoint/lg/login-submit",
        "uas/login-submit",
    )

    def open_public_site(self, website_url: str) -> None:
        """Open the LinkedIn public homepage."""
        self.open_url(website_url)

    def is_public_site_loaded(self) -> bool:
        """Verify LinkedIn public homepage or feed is loaded."""
        title = self.get_title().lower()
        url = self.get_current_url().lower()
        return "linkedin" in title or "linkedin.com" in url

    def navigate_to_login_page(self, login_url: str) -> None:
        """Navigate to the LinkedIn login page via sign-in button or direct URL."""
        clicked = self.click_first_visible(
            [self.PUBLIC_NAV_SIGN_IN, self.PUBLIC_SIGN_IN_FALLBACK],
            timeout=5,
        )
        if not clicked or "/login" not in self.get_current_url().lower():
            self.open_url(login_url)

    def is_login_page_displayed(self) -> bool:
        """Check whether username and password fields are visible."""
        user_el = self.find_first_visible(self.USERNAME_INPUTS, timeout=EXPLICIT_WAIT_SECONDS)
        pass_el = self.find_first_visible(self.PASSWORD_INPUTS, timeout=EXPLICIT_WAIT_SECONDS)
        return user_el is not None and pass_el is not None

    def enter_credentials(self, username: str, password: str) -> None:
        """Fill in username and password fields."""
        user_el = self.find_first_visible(self.USERNAME_INPUTS, timeout=EXPLICIT_WAIT_SECONDS)
        pass_el = self.find_first_visible(self.PASSWORD_INPUTS, timeout=EXPLICIT_WAIT_SECONDS)
        assert user_el is not None and pass_el is not None, "Login inputs not found"
        user_el.clear()
        user_el.send_keys(username)
        pass_el.clear()
        pass_el.send_keys(password)

    def submit_login(self) -> None:
        """Scroll to and click the Sign in submit button."""
        clicked = self.click_first_visible(self.SUBMIT_BUTTONS, timeout=EXPLICIT_WAIT_SECONDS)
        assert clicked, "Sign in submit button was not clickable"

    def login(self, username: str, password: str) -> None:
        """Perform complete login submission."""
        self.enter_credentials(username, password)
        self.submit_login()

    def get_validation_error_message(self, timeout: int = EXPLICIT_WAIT_SECONDS) -> str:
        """Return any displayed login validation error message."""
        element = self.find_first_visible(
            [
                self.ERROR_FOR_PASSWORD,
                self.ERROR_FOR_USERNAME,
                self.ALERT_ERROR,
                self.VALIDATION_TEXT_FALLBACK,
            ],
            timeout=timeout,
        )
        return (element.text or "").strip() if element else ""

    def is_security_checkpoint_present(self) -> bool:
        """Detect if LinkedIn presented a CAPTCHA, OTP, or security verification."""
        current_url = self.get_current_url().lower()
        if any(marker in current_url for marker in self.SECURITY_CHALLENGE_INDICATORS):
            return True
        challenge_el = self.find_first_visible(
            [
                (By.CSS_SELECTOR, "iframe[src*='captcha'], iframe[src*='arkose']"),
                (By.ID, "captcha-internal"),
                (By.CSS_SELECTOR, "input[name='pin']"),
            ],
            timeout=2,
        )
        return challenge_el is not None

    def wait_for_manual_login_checkpoint(
        self, timeout: int = MANUAL_LOGIN_WAIT_SECONDS
    ) -> bool:
        """Wait for a human user to complete login/verification manually in the browser.

        Never attempts to bypass CAPTCHA, OTP, or MFA.
        """
        self.logger.info(
            "Manual login checkpoint active: waiting up to %s seconds for /feed...",
            timeout,
        )
        return wait_for_url_contains(self.driver, "/feed", timeout=timeout)

"""Base Page Object containing shared Selenium interaction helpers."""

from typing import Iterable, List, Optional, Tuple

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from config.config import EXPLICIT_WAIT_SECONDS
from utilities.logger import get_logger
from utilities.waits import (
    Locator,
    wait_for_all_present,
    wait_for_any_visible,
    wait_for_clickable,
    wait_for_document_ready,
    wait_for_visibility,
)


class BasePage:
    """Base class inherited by all LinkedIn Page Object classes."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.logger = get_logger(self.__class__.__name__)

    def open_url(self, url: str) -> None:
        """Navigate to ``url`` and wait for document readiness."""
        self.logger.info("Navigating to %s", url)
        self.driver.get(url)
        wait_for_document_ready(self.driver)

    def get_title(self) -> str:
        """Return the current browser page title."""
        return self.driver.title or ""

    def get_current_url(self) -> str:
        """Return the current browser URL."""
        return self.driver.current_url or ""

    def is_visible(
        self, locator: Locator, timeout: int = EXPLICIT_WAIT_SECONDS
    ) -> bool:
        """Return True if ``locator`` becomes visible within ``timeout``."""
        try:
            el = wait_for_visibility(self.driver, locator, timeout=timeout)
            return el.is_displayed()
        except TimeoutException:
            return False

    def find_first_visible(
        self, locators: Iterable[Locator], timeout: int = EXPLICIT_WAIT_SECONDS
    ) -> Optional[WebElement]:
        """Return the first visible WebElement from a list of fallback locators."""
        return wait_for_any_visible(self.driver, locators, timeout=timeout)

    def click(self, locator: Locator, timeout: int = EXPLICIT_WAIT_SECONDS) -> None:
        """Wait until ``locator`` is clickable and click it."""
        element = wait_for_clickable(self.driver, locator, timeout=timeout)
        element.click()

    def click_first_visible(
        self, locators: Iterable[Locator], timeout: int = EXPLICIT_WAIT_SECONDS
    ) -> bool:
        """Click the first visible element among ``locators``. Returns True if clicked."""
        element = self.find_first_visible(locators, timeout=timeout)
        if element is None:
            return False
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()
        return True

    def enter_text(
        self, locator: Locator, text: str, timeout: int = EXPLICIT_WAIT_SECONDS
    ) -> None:
        """Clear an input field and type ``text`` into it."""
        element = wait_for_visibility(self.driver, locator, timeout=timeout)
        element.clear()
        element.send_keys(text)

    def get_text(
        self, locator: Locator, timeout: int = EXPLICIT_WAIT_SECONDS
    ) -> str:
        """Return stripped visible text of ``locator``, or empty string on timeout."""
        try:
            element = wait_for_visibility(self.driver, locator, timeout=timeout)
            return (element.text or "").strip()
        except TimeoutException:
            return ""

    def find_elements_safe(
        self, locator: Locator, timeout: int = EXPLICIT_WAIT_SECONDS
    ) -> List[WebElement]:
        """Wait for presence of elements matching ``locator``; return empty list on timeout."""
        try:
            return wait_for_all_present(self.driver, locator, timeout=timeout)
        except TimeoutException:
            return []

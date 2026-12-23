"""Explicit wait helpers built on Selenium WebDriverWait."""

from typing import Iterable, List, Optional, Tuple

from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import EXPLICIT_WAIT_SECONDS


Locator = Tuple[str, str]


def wait_for_visibility(
    driver: WebDriver,
    locator: Locator,
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> WebElement:
    """Wait until an element located by ``locator`` is visible on the page."""
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )


def wait_for_clickable(
    driver: WebDriver,
    locator: Locator,
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> WebElement:
    """Wait until an element located by ``locator`` is clickable."""
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )


def wait_for_presence(
    driver: WebDriver,
    locator: Locator,
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> WebElement:
    """Wait until an element located by ``locator`` is present in the DOM."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located(locator)
    )


def wait_for_all_present(
    driver: WebDriver,
    locator: Locator,
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> List[WebElement]:
    """Wait until at least one matching element is present and return all matches."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_all_elements_located(locator)
    )


def wait_for_any_visible(
    driver: WebDriver,
    locators: Iterable[Locator],
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> Optional[WebElement]:
    """Wait until any locator in ``locators`` becomes visible, returning the element."""
    locator_list = list(locators)

    def _any_visible(drv: WebDriver) -> Optional[WebElement]:
        for loc in locator_list:
            elements = drv.find_elements(*loc)
            for el in elements:
                try:
                    if el.is_displayed():
                        return el
                except StaleElementReferenceException:
                    continue
        return None

    try:
        return WebDriverWait(driver, timeout).until(_any_visible)
    except TimeoutException:
        return None


def wait_for_url_contains(
    driver: WebDriver,
    fragment: str,
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> bool:
    """Wait until the current URL contains ``fragment``."""
    try:
        return bool(
            WebDriverWait(driver, timeout).until(EC.url_contains(fragment))
        )
    except TimeoutException:
        return False


def wait_for_document_ready(
    driver: WebDriver,
    timeout: int = EXPLICIT_WAIT_SECONDS,
) -> bool:
    """Wait until ``document.readyState`` equals ``complete``."""
    try:
        return bool(
            WebDriverWait(driver, timeout).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        )
    except TimeoutException:
        return False

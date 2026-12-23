"""Explicit WebDriverWait helper functions."""

from typing import List, Tuple
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = Tuple[str, str]
DEFAULT_TIMEOUT = 10


def wait_visible(driver: WebDriver, locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> WebElement:
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))


def wait_clickable(driver: WebDriver, locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> WebElement:
    return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))


def wait_all_visible(driver: WebDriver, locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> List[WebElement]:
    try:
        return WebDriverWait(driver, timeout).until(EC.visibility_of_all_elements_located(locator))
    except TimeoutException:
        return []


def wait_url_contains(driver: WebDriver, fragment: str, timeout: int = DEFAULT_TIMEOUT) -> bool:
    try:
        return bool(WebDriverWait(driver, timeout).until(EC.url_contains(fragment)))
    except TimeoutException:
        return False

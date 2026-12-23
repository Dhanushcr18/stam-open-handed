"""WebDriver factory using Selenium 4 Selenium Manager for Chrome."""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver

from config.config import (
    DEFAULT_BROWSER,
    HEADLESS,
    IMPLICIT_WAIT_SECONDS,
    PAGE_LOAD_TIMEOUT_SECONDS,
)
from utilities.logger import get_logger

logger = get_logger(__name__)


def create_driver(
    browser: str = DEFAULT_BROWSER,
    headless: bool = HEADLESS,
) -> WebDriver:
    """Create and configure a Selenium WebDriver instance.

    Uses Selenium 4's built-in Selenium Manager to automatically resolve the
    matching browser driver without manual driver downloads.

    Args:
        browser: Browser name (currently supports ``chrome``).
        headless: Whether to launch Chrome in headless mode.

    Returns:
        Configured Selenium WebDriver instance.

    Raises:
        ValueError: If an unsupported browser name is supplied.
    """
    browser_name = browser.strip().lower()
    if browser_name != "chrome":
        raise ValueError(
            f"Unsupported browser '{browser}'. This project targets Google Chrome."
        )

    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    logger.info("Initializing Chrome WebDriver (headless=%s) via Selenium Manager", headless)
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(IMPLICIT_WAIT_SECONDS)
    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT_SECONDS)
    return driver

"""Chrome WebDriver factory using Selenium 4 Selenium Manager (visible mode)."""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver

from utilities.logger import get_logger

logger = get_logger(__name__)


def create_driver(headless: bool = False) -> WebDriver:
    """Create a visible Chrome WebDriver session for ProConnect testing."""
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    logger.info("Launching Chrome WebDriver (headless=%s)", headless)
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(0)
    driver.set_page_load_timeout(25)
    return driver

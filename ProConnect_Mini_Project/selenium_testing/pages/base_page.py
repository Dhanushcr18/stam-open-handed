"""Base Page Object for ProConnect."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from utilities.waits import Locator, wait_all_visible, wait_clickable, wait_visible


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def open(self, url: str) -> None:
        self.driver.get(url)

    def click(self, locator: Locator, timeout: int = 10) -> None:
        el = wait_clickable(self.driver, locator, timeout=timeout)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        el.click()

    def type_text(self, locator: Locator, text: str, timeout: int = 10) -> None:
        el = wait_visible(self.driver, locator, timeout=timeout)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator: Locator, timeout: int = 10) -> str:
        return wait_visible(self.driver, locator, timeout=timeout).text.strip()

    def is_visible(self, locator: Locator, timeout: int = 5) -> bool:
        try:
            return wait_visible(self.driver, locator, timeout=timeout).is_displayed()
        except TimeoutException:
            return False

    def find_all_visible(self, locator: Locator, timeout: int = 8):
        return wait_all_visible(self.driver, locator, timeout=timeout)

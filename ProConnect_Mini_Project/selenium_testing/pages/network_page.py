"""Page Object for ProConnect My Network page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class NetworkPage(BasePage):
    NAV_NETWORK = (By.CSS_SELECTOR, "[data-testid='nav-network']")
    NETWORK_PAGE = (By.CSS_SELECTOR, "[data-testid='network-page']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "[data-testid='network-search-input']")
    SEARCH_BTN = (By.CSS_SELECTOR, "[data-testid='network-search-btn']")
    USER_CARDS = (By.CSS_SELECTOR, "[data-testid^='network-user-card-']")

    def open_network(self) -> None:
        self.click(self.NAV_NETWORK)
        self.is_visible(self.NETWORK_PAGE, timeout=8)

    def search_users(self, keyword: str) -> None:
        self.type_text(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BTN)

    def find_user_id_by_name(self, full_name: str) -> str | None:
        for card in self.find_all_visible(self.USER_CARDS, timeout=8):
            if full_name in card.text:
                tid = card.get_attribute("data-testid") or ""
                return tid.replace("network-user-card-", "")
        return None

    def send_connection_request(self, user_id: str) -> None:
        self.click((By.CSS_SELECTOR, f"[data-testid='connect-btn-{user_id}']"))

    def accept_connection_request(self, user_id: str) -> None:
        self.click((By.CSS_SELECTOR, f"[data-testid='accept-btn-{user_id}']"))

    def get_connection_status(self, user_id: str) -> str:
        return self.get_text((By.CSS_SELECTOR, f"[data-testid='connection-status-{user_id}']"))

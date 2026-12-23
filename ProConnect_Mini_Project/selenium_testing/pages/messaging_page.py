"""Page Object for ProConnect Messaging page."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class MessagingPage(BasePage):
    NAV_MESSAGING = (By.CSS_SELECTOR, "[data-testid='nav-messaging']")
    MESSAGING_PAGE = (By.CSS_SELECTOR, "[data-testid='messaging-page']")
    PEERS = (By.CSS_SELECTOR, "[data-testid^='conversation-peer-']")
    MESSAGES_LIST = (By.CSS_SELECTOR, "[data-testid='messages-list']")
    MESSAGE_INPUT = (By.CSS_SELECTOR, "[data-testid='message-input']")
    SEND_BTN = (By.CSS_SELECTOR, "[data-testid='message-send-btn']")

    def open_messaging(self) -> None:
        self.click(self.NAV_MESSAGING)
        self.is_visible(self.MESSAGING_PAGE, timeout=8)

    def select_peer_by_name(self, peer_name: str) -> None:
        for peer in self.find_all_visible(self.PEERS, timeout=8):
            if peer_name in peer.text:
                peer.click()
                return
        raise AssertionError(f"Peer '{peer_name}' not found in conversation list")

    def send_message(self, content: str) -> None:
        self.type_text(self.MESSAGE_INPUT, content)
        self.click(self.SEND_BTN)
        WebDriverWait(self.driver, 8).until(
            lambda d: content in d.find_element(*self.MESSAGES_LIST).text
        )

    def get_messages_text(self) -> str:
        return self.get_text(self.MESSAGES_LIST)

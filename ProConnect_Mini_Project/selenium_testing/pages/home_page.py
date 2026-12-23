"""Page Object for ProConnect Home Feed."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class HomePage(BasePage):
    FEED_PAGE = (By.CSS_SELECTOR, "[data-testid='home-feed-page']")
    POST_INPUT = (By.CSS_SELECTOR, "[data-testid='create-post-input']")
    POST_SUBMIT = (By.CSS_SELECTOR, "[data-testid='create-post-submit']")
    POST_CONTENTS = (By.CSS_SELECTOR, "[data-testid^='post-content-']")
    NAV_PROFILE = (By.CSS_SELECTOR, "[data-testid='nav-profile']")
    NAV_NETWORK = (By.CSS_SELECTOR, "[data-testid='nav-network']")
    NAV_JOBS = (By.CSS_SELECTOR, "[data-testid='nav-jobs']")
    NAV_MESSAGING = (By.CSS_SELECTOR, "[data-testid='nav-messaging']")
    NAV_NOTIFICATIONS = (By.CSS_SELECTOR, "[data-testid='nav-notifications']")
    NAV_ADMIN = (By.CSS_SELECTOR, "[data-testid='nav-admin']")

    def is_loaded(self) -> bool:
        return self.is_visible(self.FEED_PAGE, timeout=8)

    def create_post(self, content: str) -> None:
        self.type_text(self.POST_INPUT, content)
        self.click(self.POST_SUBMIT)
        WebDriverWait(self.driver, 8).until(
            lambda d: any(content in el.text for el in d.find_elements(*self.POST_CONTENTS))
        )

    def get_post_id_for_content(self, text: str) -> str | None:
        for el in self.find_all_visible(self.POST_CONTENTS, timeout=8):
            if text in el.text:
                tid = el.get_attribute("data-testid") or ""
                return tid.replace("post-content-", "")
        return None

    def like_post(self, post_id: str) -> str:
        loc = (By.CSS_SELECTOR, f"[data-testid='like-post-{post_id}']")
        before = self.get_text(loc)
        self.click(loc)
        WebDriverWait(self.driver, 8).until(lambda d: d.find_element(*loc).text.strip() != before)
        return self.get_text(loc)

    def add_comment(self, post_id: str, comment_text: str) -> None:
        self.type_text((By.CSS_SELECTOR, f"[data-testid='comment-input-{post_id}']"), comment_text)
        self.click((By.CSS_SELECTOR, f"[data-testid='comment-submit-{post_id}']"))

    def delete_post(self, post_id: str) -> None:
        self.click((By.CSS_SELECTOR, f"[data-testid='delete-post-{post_id}']"))

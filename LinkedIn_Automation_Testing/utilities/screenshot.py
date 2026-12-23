"""Screenshot capture utility for test evidence and failure diagnostics."""

from datetime import datetime
from pathlib import Path
from typing import Optional

from selenium.webdriver.remote.webdriver import WebDriver

from config.config import SCREENSHOTS_DIR
from utilities.logger import get_logger

logger = get_logger(__name__)


def capture_screenshot(driver: Optional[WebDriver], name_prefix: str) -> Optional[Path]:
    """Capture a PNG screenshot of the current browser viewport.

    Args:
        driver: Active Selenium WebDriver instance.
        name_prefix: Identifier prefix for the screenshot filename (e.g., ``TC01_PASS``).

    Returns:
        Path to the saved screenshot file, or ``None`` if capture failed.
    """
    if driver is None:
        return None

    try:
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        safe_prefix = "".join(
            ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in name_prefix
        )
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = SCREENSHOTS_DIR / f"{safe_prefix}_{timestamp}.png"
        driver.save_screenshot(str(file_path))
        logger.info("Saved screenshot: %s", file_path)
        return file_path
    except Exception as exc:  # pragma: no cover - defensive guard
        logger.warning("Failed to capture screenshot '%s': %s", name_prefix, exc)
        return None

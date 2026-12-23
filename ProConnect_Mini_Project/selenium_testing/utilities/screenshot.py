"""Screenshot capture utility saving evidence to reports/screenshots and root screenshots/."""

from datetime import datetime
from pathlib import Path
from typing import Optional
from selenium.webdriver.remote.webdriver import WebDriver

from utilities.logger import get_logger

logger = get_logger(__name__)
BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_SS_DIR = BASE_DIR / "reports" / "screenshots"
ROOT_SS_DIR = BASE_DIR.parent / "screenshots"


def capture_screenshot(driver: Optional[WebDriver], prefix: str) -> Optional[Path]:
    if driver is None:
        return None
    try:
        REPORTS_SS_DIR.mkdir(parents=True, exist_ok=True)
        ROOT_SS_DIR.mkdir(parents=True, exist_ok=True)
        safe = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in prefix)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{safe}_{ts}.png"
        target = REPORTS_SS_DIR / filename
        driver.save_screenshot(str(target))
        # Also mirror key screenshots into ProConnect_Mini_Project/screenshots/
        (ROOT_SS_DIR / filename).write_bytes(target.read_bytes())
        logger.info("Saved screenshot: %s", target)
        return target
    except Exception as exc:
        logger.warning("Screenshot failed for %s: %s", prefix, exc)
        return None

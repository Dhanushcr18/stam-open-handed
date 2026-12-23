"""CSV reader utility for loading external test data dynamically."""

import csv
import time
from pathlib import Path
from typing import Dict, List, Optional


TEST_DATA_DIR = Path(__file__).resolve().parent.parent / "test_data"


def read_csv_data(filename: str) -> List[Dict[str, str]]:
    path = TEST_DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    ts = str(int(time.time()))
    rows: List[Dict[str, str]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            cleaned = {
                (k.strip() if k else ""): (v.strip().replace("{ts}", ts) if isinstance(v, str) else "")
                for k, v in row.items()
                if k is not None
            }
            rows.append(cleaned)
    return rows


def get_test_row(filename: str, test_id: str) -> Optional[Dict[str, str]]:
    for row in read_csv_data(filename):
        if row.get("test_id") == test_id:
            return row
    return None

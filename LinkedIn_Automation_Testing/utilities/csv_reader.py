"""Utility module for reading external CSV test data files."""

import csv
from pathlib import Path
from typing import Dict, List, Optional


def read_csv_data(file_path: Path | str) -> List[Dict[str, str]]:
    """Load all rows from a CSV file as a list of dictionaries.

    Args:
        file_path: Path to the CSV file.

    Returns:
        List of row dictionaries with stripped keys and values.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Test data CSV file not found: {path}")

    rows: List[Dict[str, str]] = []
    with path.open(mode="r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            cleaned = {
                (k.strip() if k is not None else ""): (v.strip() if v is not None else "")
                for k, v in row.items()
            }
            rows.append(cleaned)
    return rows


def get_row_by_test_id(file_path: Path | str, test_id: str) -> Optional[Dict[str, str]]:
    """Return the first row matching the given ``test_id`` from a CSV file.

    Args:
        file_path: Path to the CSV file.
        test_id: Test identifier (e.g., ``TC01``).

    Returns:
        Matching row dictionary, or ``None`` if not found.
    """
    for row in read_csv_data(file_path):
        if row.get("test_id") == test_id:
            return row
    return None

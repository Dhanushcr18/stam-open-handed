"""Convenience test runner script that executes pytest and builds HTML reports."""

import subprocess
import sys
from pathlib import Path

from config.config import PYTEST_HTML_REPORT_PATH
from utilities.report_generator import generate_dashboard


def main() -> int:
    """Run the pytest suite with pytest-html and regenerate the custom dashboard."""
    project_root = Path(__file__).resolve().parent
    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "-v",
        f"--html={PYTEST_HTML_REPORT_PATH}",
        "--self-contained-html",
        *sys.argv[1:],
    ]
    print(f"Executing: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=str(project_root))
    dashboard_path = generate_dashboard()
    print(f"\nPytest HTML Report : {PYTEST_HTML_REPORT_PATH}")
    print(f"Custom Dashboard   : {dashboard_path}")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())

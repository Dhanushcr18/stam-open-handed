"""HTML Dashboard Generator reading actual pytest execution results."""

import html
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from config.config import DASHBOARD_HTML_PATH, RESULTS_JSON_PATH


def generate_dashboard(
    results_json_path: Path = RESULTS_JSON_PATH,
    output_html_path: Path = DASHBOARD_HTML_PATH,
) -> Path:
    """Render a dark-and-blue LinkedIn-themed HTML dashboard from actual test results."""
    if not results_json_path.exists():
        data: Dict[str, Any] = {
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_duration": 0.0,
            "tests": [],
        }
    else:
        data = json.loads(results_json_path.read_text(encoding="utf-8"))

    tests: List[Dict[str, Any]] = data.get("tests", [])
    total = len(tests)
    passed = sum(1 for t in tests if t.get("status") == "PASS")
    failed = sum(1 for t in tests if t.get("status") == "FAIL")
    skipped = sum(1 for t in tests if t.get("status") == "SKIPPED")
    pass_pct = round((passed / total) * 100, 1) if total > 0 else 0.0
    total_duration = round(float(data.get("total_duration", 0.0)), 2)
    generated_at = html.escape(str(data.get("generated_at", "")))

    rows_html = []
    for t in tests:
        status = t.get("status", "UNKNOWN")
        badge_cls = {
            "PASS": "badge-pass",
            "FAIL": "badge-fail",
            "SKIPPED": "badge-skip",
        }.get(status, "badge-skip")

        screenshot_rel = t.get("screenshot", "")
        if screenshot_rel:
            ss_link = (
                f'<a class="ss-link" href="{html.escape(screenshot_rel)}" '
                f'target="_blank">View Screenshot</a>'
            )
        else:
            ss_link = '<span class="muted">N/A</span>'

        rows_html.append(
            f"""
            <tr>
                <td><strong>{html.escape(str(t.get("test_id", "")))}</strong></td>
                <td>{html.escape(str(t.get("scenario", "")))}</td>
                <td><span class="badge {badge_cls}">{html.escape(status)}</span></td>
                <td>{html.escape(str(t.get("expected_result", "")))}</td>
                <td>{html.escape(str(t.get("actual_result", "")))}</td>
                <td>{float(t.get("duration", 0.0)):.2f}s</td>
                <td>{ss_link}</td>
            </tr>
            """
        )

    table_body = "\n".join(rows_html) if rows_html else (
        '<tr><td colspan="7" class="muted" style="text-align:center;">No test results recorded yet.</td></tr>'
    )

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>LinkedIn Automation Testing Dashboard</title>
<style>
  :root {{
    --bg: #0b1220;
    --card: #111b2e;
    --border: #1e2d4a;
    --accent: #0a66c2;
    --accent-light: #378fe9;
    --text: #e6edf7;
    --muted: #93a4be;
    --pass: #22c55e;
    --fail: #ef4444;
    --skip: #f59e0b;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: var(--bg);
    color: var(--text);
    padding: 32px;
    line-height: 1.5;
  }}
  .container {{ max-width: 1280px; margin: 0 auto; }}
  header {{
    background: linear-gradient(135deg, #0d1b33 0%, #0a66c2 140%);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 28px 32px;
    margin-bottom: 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 16px;
  }}
  header h1 {{ font-size: 1.65rem; font-weight: 700; color: #fff; }}
  header p {{ color: #cfe2ff; margin-top: 6px; font-size: 0.95rem; }}
  .meta-box {{ text-align: right; font-size: 0.88rem; color: #dbeafe; }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 16px;
    margin-bottom: 24px;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px 20px;
  }}
  .card .label {{ font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }}
  .card .value {{ font-size: 2rem; font-weight: 700; margin-top: 6px; }}
  .c-pass {{ color: var(--pass); }}
  .c-fail {{ color: var(--fail); }}
  .c-skip {{ color: var(--skip); }}
  .c-accent {{ color: var(--accent-light); }}
  .panel {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 24px;
    overflow-x: auto;
  }}
  .panel h2 {{ font-size: 1.15rem; margin-bottom: 16px; color: #fff; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
  th, td {{
    text-align: left;
    padding: 12px 14px;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }}
  th {{
    color: var(--muted);
    font-weight: 600;
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }}
  tr:hover td {{ background: rgba(55, 143, 233, 0.06); }}
  .badge {{
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
  }}
  .badge-pass {{ background: rgba(34, 197, 94, 0.16); color: var(--pass); }}
  .badge-fail {{ background: rgba(239, 68, 68, 0.16); color: var(--fail); }}
  .badge-skip {{ background: rgba(245, 158, 11, 0.16); color: var(--skip); }}
  .ss-link {{ color: var(--accent-light); text-decoration: none; font-weight: 600; }}
  .ss-link:hover {{ text-decoration: underline; }}
  .muted {{ color: var(--muted); }}
  footer {{ margin-top: 20px; text-align: center; font-size: 0.82rem; color: var(--muted); }}
</style>
</head>
<body>
<div class="container">
  <header>
    <div>
      <h1>LinkedIn – Web Application Automation Testing Dashboard</h1>
      <p>Selenium WebDriver 4 &bull; Pytest &bull; Page Object Model &bull; External CSV Data Driven</p>
    </div>
    <div class="meta-box">
      <div><strong>AUT:</strong> https://www.linkedin.com/</div>
      <div><strong>Executed:</strong> {generated_at}</div>
      <div><strong>Total Duration:</strong> {total_duration}s</div>
    </div>
  </header>

  <section class="grid">
    <div class="card"><div class="label">Total Test Cases</div><div class="value">{total}</div></div>
    <div class="card"><div class="label">Passed</div><div class="value c-pass">{passed}</div></div>
    <div class="card"><div class="label">Failed</div><div class="value c-fail">{failed}</div></div>
    <div class="card"><div class="label">Skipped</div><div class="value c-skip">{skipped}</div></div>
    <div class="card"><div class="label">Pass Percentage</div><div class="value c-accent">{pass_pct}%</div></div>
  </section>

  <section class="panel">
    <h2>Test Execution Summary</h2>
    <table>
      <thead>
        <tr>
          <th>Test ID</th>
          <th>Test Scenario</th>
          <th>Status</th>
          <th>Expected Result</th>
          <th>Actual Result</th>
          <th>Duration</th>
          <th>Screenshot</th>
        </tr>
      </thead>
      <tbody>
        {table_body}
      </tbody>
    </table>
  </section>

  <footer>
    Generated dynamically from actual Pytest execution results (<code>reports/results.json</code>).
  </footer>
</div>
</body>
</html>
"""
    output_html_path.parent.mkdir(parents=True, exist_ok=True)
    output_html_path.write_text(page_html, encoding="utf-8")
    return output_html_path

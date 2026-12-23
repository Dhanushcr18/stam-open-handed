"""Generates a dark-blue ProConnect Testing Dashboard from actual pytest results."""

import html
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_JSON = BASE_DIR / "reports" / "results.json"
DASHBOARD_HTML = BASE_DIR / "reports" / "dashboard.html"


def generate_dashboard() -> Path:
    if RESULTS_JSON.exists():
        data: Dict[str, Any] = json.loads(RESULTS_JSON.read_text(encoding="utf-8"))
    else:
        data = {"generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "total_duration": 0.0, "tests": []}

    tests: List[Dict[str, Any]] = data.get("tests", [])
    total = len(tests)
    passed = sum(1 for t in tests if t.get("status") == "PASS")
    failed = sum(1 for t in tests if t.get("status") == "FAIL")
    skipped = sum(1 for t in tests if t.get("status") == "SKIPPED")
    pass_pct = round((passed / total) * 100, 1) if total else 0.0
    duration = round(float(data.get("total_duration", 0.0)), 2)

    rows = []
    for t in tests:
        st = t.get("status", "UNKNOWN")
        cls = {"PASS": "badge-pass", "FAIL": "badge-fail", "SKIPPED": "badge-skip"}.get(st, "badge-skip")
        ss = t.get("screenshot", "")
        ss_html = f'<a class="ss-link" href="{html.escape(ss)}" target="_blank">View</a>' if ss else '<span class="muted">N/A</span>'
        rows.append(
            f"<tr><td><strong>{html.escape(str(t.get('test_id','')))}</strong></td>"
            f"<td>{html.escape(str(t.get('scenario','')))}</td>"
            f"<td><span class='badge {cls}'>{html.escape(st)}</span></td>"
            f"<td>{html.escape(str(t.get('expected_result','')))}</td>"
            f"<td>{html.escape(str(t.get('actual_result','')))}</td>"
            f"<td>{float(t.get('duration',0.0)):.2f}s</td>"
            f"<td>{ss_html}</td></tr>"
        )

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>ProConnect – Selenium Automation Dashboard</title>
<style>
  :root {{ --bg:#071021; --card:#0e1b33; --border:#1b3054; --accent:#2563eb; --text:#e8eef8; --muted:#94a3b8; --pass:#22c55e; --fail:#ef4444; --skip:#f59e0b; }}
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:'Segoe UI',system-ui,sans-serif; background:var(--bg); color:var(--text); padding:28px; }}
  .wrap {{ max-width:1320px; margin:0 auto; }}
  header {{ background:linear-gradient(135deg,#0d1b36,#1d4ed8 145%); border:1px solid var(--border); border-radius:14px; padding:24px 28px; margin-bottom:22px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px; }}
  header h1 {{ font-size:1.55rem; }}
  header p {{ color:#cbd5e1; font-size:0.9rem; margin-top:4px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(175px,1fr)); gap:14px; margin-bottom:22px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px 18px; }}
  .label {{ font-size:0.75rem; text-transform:uppercase; color:var(--muted); }}
  .val {{ font-size:1.9rem; font-weight:700; margin-top:4px; }}
  .pass {{ color:var(--pass); }} .fail {{ color:var(--fail); }} .skip {{ color:var(--skip); }} .acc {{ color:#60a5fa; }}
  .panel {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:22px; overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:0.88rem; margin-top:12px; }}
  th,td {{ text-align:left; padding:10px 12px; border-bottom:1px solid var(--border); vertical-align:top; }}
  th {{ color:var(--muted); font-size:0.76rem; text-transform:uppercase; }}
  .badge {{ padding:3px 9px; border-radius:999px; font-size:0.75rem; font-weight:700; }}
  .badge-pass {{ background:rgba(34,197,94,.16); color:var(--pass); }}
  .badge-fail {{ background:rgba(239,68,68,.16); color:var(--fail); }}
  .badge-skip {{ background:rgba(245,158,11,.16); color:var(--skip); }}
  .ss-link {{ color:#60a5fa; text-decoration:none; font-weight:600; }}
  .muted {{ color:var(--muted); }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>ProConnect – Selenium Automation Testing Dashboard</h1>
      <p>AUT: http://127.0.0.1:5173/ &bull; Backend: http://127.0.0.1:5000/ &bull; Selenium 4 + Pytest + POM</p>
    </div>
    <div style="text-align:right;font-size:.86rem;color:#dbeafe;">
      <div><strong>Executed:</strong> {html.escape(str(data.get('generated_at','')))}</div>
      <div><strong>Total Duration:</strong> {duration}s</div>
    </div>
  </header>
  <section class="grid">
    <div class="card"><div class="label">Total Test Cases</div><div class="val">{total}</div></div>
    <div class="card"><div class="label">Passed</div><div class="val pass">{passed}</div></div>
    <div class="card"><div class="label">Failed</div><div class="val fail">{failed}</div></div>
    <div class="card"><div class="label">Skipped</div><div class="val skip">{skipped}</div></div>
    <div class="card"><div class="label">Pass Percentage</div><div class="val acc">{pass_pct}%</div></div>
  </section>
  <section class="panel">
    <h2>Test Case Execution Results (TC01–TC37)</h2>
    <table>
      <thead><tr><th>Test ID</th><th>Scenario</th><th>Status</th><th>Expected</th><th>Actual</th><th>Time</th><th>Screenshot</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </section>
</div>
</body>
</html>"""
    DASHBOARD_HTML.parent.mkdir(parents=True, exist_ok=True)
    DASHBOARD_HTML.write_text(page, encoding="utf-8")
    return DASHBOARD_HTML

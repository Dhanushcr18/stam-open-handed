"""Generates Excel workbooks and the 29-chapter Word documentation for ProConnect."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

SELENIUM_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = SELENIUM_DIR.parent
DOCS_DIR = PROJECT_ROOT / "documentation"
RESULTS_JSON = SELENIUM_DIR / "reports" / "results.json"
SCREENSHOTS_DIR = SELENIUM_DIR / "reports" / "screenshots"

TEST_SPECS: List[Dict[str, str]] = [
    {"id": "TC01", "scenario": "Open website", "pre": "Frontend & backend running", "data": "http://127.0.0.1:5173", "exp": "ProConnect"},
    {"id": "TC02", "scenario": "Register a new user", "pre": "On /register page", "data": "Ananya Rao, unique email", "exp": "User registered and redirected to feed"},
    {"id": "TC03", "scenario": "Register with invalid email", "pre": "On /register page", "data": "email=not-an-email", "exp": "Please enter a valid email address."},
    {"id": "TC04", "scenario": "Login with valid credentials", "pre": "Seeded user exists", "data": "aarav@proconnect.local", "exp": "Home Feed"},
    {"id": "TC05", "scenario": "Login with invalid credentials", "pre": "On /login page", "data": "WrongPass@999", "exp": "Invalid email or password."},
    {"id": "TC06", "scenario": "Logout successfully", "pre": "User is logged in", "data": "Click nav-logout", "exp": "Sign in"},
    {"id": "TC07", "scenario": "Open user profile", "pre": "User is logged in", "data": "Profile nav", "exp": "Aarav Sharma"},
    {"id": "TC08", "scenario": "Edit profile headline", "pre": "On own profile", "data": "Lead Python & Selenium Architect", "exp": "Lead Python & Selenium Architect"},
    {"id": "TC09", "scenario": "Update user skills", "pre": "On own profile", "data": "Pytest", "exp": "Pytest"},
    {"id": "TC10", "scenario": "Verify updated profile information", "pre": "Profile updated", "data": "Reload profile", "exp": "Profile updated"},
    {"id": "TC11", "scenario": "Create a post", "pre": "On Home Feed", "data": "Automated post created by Selenium...", "exp": "Post appears in feed"},
    {"id": "TC12", "scenario": "Verify post appears in feed", "pre": "Post created", "data": "Reload feed", "exp": "Post content visible"},
    {"id": "TC13", "scenario": "Like a post", "pre": "Post visible in feed", "data": "Click Like button", "exp": "Like (1)"},
    {"id": "TC14", "scenario": "Add a comment", "pre": "Post visible in feed", "data": "Great automated test post!", "exp": "Great automated test post!"},
    {"id": "TC15", "scenario": "Delete own post", "pre": "Own post exists", "data": "Post to be deleted by Selenium test", "exp": "Post removed from feed"},
    {"id": "TC16", "scenario": "Search for users", "pre": "On My Network", "data": "Priya", "exp": "Priya Nair"},
    {"id": "TC17", "scenario": "Send connection request", "pre": "On My Network", "data": "Sneha Kulkarni", "exp": "Pending Request"},
    {"id": "TC18", "scenario": "Accept connection request", "pre": "Incoming request exists", "data": "Rohan Verma", "exp": "Connected"},
    {"id": "TC19", "scenario": "Verify connection status", "pre": "Connection accepted", "data": "Rohan Verma", "exp": "Connected"},
    {"id": "TC20", "scenario": "Open jobs page", "pre": "User is logged in", "data": "Jobs nav", "exp": "Jobs Board"},
    {"id": "TC21", "scenario": "Search jobs by title", "pre": "On Jobs page", "data": "Python Developer", "exp": "Python Developer"},
    {"id": "TC22", "scenario": "Search jobs by location", "pre": "On Jobs page", "data": "Bengaluru", "exp": "Bengaluru"},
    {"id": "TC23", "scenario": "Open job details", "pre": "Jobs listed", "data": "Python Developer", "exp": "About the Job"},
    {"id": "TC24", "scenario": "Apply for a job", "pre": "Job details open", "data": "Python Developer", "exp": "Applied"},
    {"id": "TC25", "scenario": "Verify job application status", "pre": "Applied to job", "data": "Python Developer", "exp": "Application Status: Applied"},
    {"id": "TC26", "scenario": "Open messaging page", "pre": "User is logged in", "data": "Messaging nav", "exp": "Messaging"},
    {"id": "TC27", "scenario": "Send a message", "pre": "Peer selected", "data": "Hello Priya! Sent via ProConnect...", "exp": "Message visible"},
    {"id": "TC28", "scenario": "Verify sent message", "pre": "Message sent", "data": "Priya Nair", "exp": "Message persisted"},
    {"id": "TC29", "scenario": "Open notifications", "pre": "User is logged in", "data": "Notifications nav", "exp": "Notifications list displayed"},
    {"id": "TC30", "scenario": "Verify notification generated after a connection request", "pre": "TC17 sent request", "data": "sneha@proconnect.local", "exp": "sent you a connection request"},
    {"id": "TC31", "scenario": "Admin login", "pre": "Admin user seeded", "data": "admin@proconnect.local", "exp": "Admin Dashboard"},
    {"id": "TC32", "scenario": "View users", "pre": "Logged in as admin", "data": "Admin users table", "exp": "Registered users table visible"},
    {"id": "TC33", "scenario": "View job listings", "pre": "Logged in as admin", "data": "Admin jobs table", "exp": "Job listings visible in admin"},
    {"id": "TC34", "scenario": "Submit empty registration form", "pre": "On /register page", "data": "All fields empty", "exp": "Full name, email, and password are required."},
    {"id": "TC35", "scenario": "Submit invalid login", "pre": "On /login page", "data": "unknown@proconnect.local", "exp": "Invalid email or password."},
    {"id": "TC36", "scenario": "Attempt unauthorized profile editing", "pre": "Logged in as Aarav", "data": "User ID 3", "exp": "Edit Profile button hidden for other user"},
    {"id": "TC37", "scenario": "Apply for an already-applied job", "pre": "Already applied in TC24", "data": "Python Developer", "exp": "You have already applied for this job."},
]


def _load_results() -> Dict[str, Dict[str, Any]]:
    if not RESULTS_JSON.exists():
        return {}
    data = json.loads(RESULTS_JSON.read_text(encoding="utf-8"))
    return {t.get("test_id", ""): t for t in data.get("tests", [])}


def generate_excel() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    results = _load_results()

    wb1 = openpyxl.Workbook()
    ws1 = wb1.active
    ws1.title = "Test Cases"
    headers1 = ["Test ID", "Test Scenario", "Preconditions", "Test Data", "Expected Result", "Actual Result", "Status"]
    ws1.append(headers1)

    wb2 = openpyxl.Workbook()
    ws2 = wb2.active
    ws2.title = "Execution Results"
    headers2 = ["Test ID", "Test Scenario", "Expected Result", "Actual Result", "Status", "Duration (s)", "Screenshot"]
    ws2.append(headers2)

    fill = PatternFill(start_color="0B57D0", end_color="0B57D0", fill_type="solid")
    font = Font(color="FFFFFF", bold=True)
    for ws, hdrs in ((ws1, headers1), (ws2, headers2)):
        for i in range(1, len(hdrs) + 1):
            c = ws.cell(row=1, column=i)
            c.fill = fill
            c.font = font
            c.alignment = Alignment(horizontal="center", vertical="center")

    for spec in TEST_SPECS:
        r = results.get(spec["id"], {})
        actual = r.get("actual_result", "Not run")
        status = r.get("status", "NOT RUN")
        dur = r.get("duration", 0.0)
        ss = r.get("screenshot", "")
        ws1.append([spec["id"], spec["scenario"], spec["pre"], spec["data"], spec["exp"], actual, status])
        ws2.append([spec["id"], spec["scenario"], spec["exp"], actual, status, dur, ss])

    for ws in (ws1, ws2):
        for col in ws.columns:
            max_len = max(len(str(c.value or "")) for c in col)
            ws.column_dimensions[col[0].column_letter].width = min(max(max_len + 4, 14), 44)

    wb1.save(DOCS_DIR / "test_cases.xlsx")
    wb2.save(DOCS_DIR / "test_execution_results.xlsx")


def _heading(doc: docx.Document, text: str) -> None:
    h = doc.add_heading(text, level=1)
    for run in h.runs:
        run.font.color.rgb = RGBColor(11, 87, 208)


def generate_word() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    results = _load_results()
    doc = docx.Document()

    # 1. Cover page
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("\n\nPROCONNECT – PROFESSIONAL NETWORKING PLATFORM\n& SELENIUM AUTOMATION TESTING\n")
    r.bold = True
    r.font.size = Pt(20)
    r.font.color.rgb = RGBColor(11, 87, 208)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.add_run(
        "College Mini-Project Report\n\nSubmitted by: [Student Name] ([Roll Number])\n"
        "Guide: [Faculty Guide Name]\n[Department Name], [College Name]\n"
        f"Academic Year: {datetime.now().year}"
    )
    doc.add_page_break()

    chapters = [
        ("2. Certificate", "[PLACEHOLDER FOR OFFICIAL COLLEGE CERTIFICATE]"),
        ("3. Declaration", "I declare that this project work on ProConnect and its Selenium automation suite is original work carried out under [Guide Name]."),
        ("4. Acknowledgement", "We thank [Guide Name], [HOD Name], and [College Name] for their guidance and support."),
        ("5. Abstract", "ProConnect is a full-stack LinkedIn-inspired professional networking platform built with React, Vite, Tailwind CSS, Python Flask, and SQLite, paired with a 37-test-case Selenium WebDriver 4 + Pytest + POM automation framework."),
        ("6. Introduction", "Professional networking platforms combine social feeds, profiles, connections, job boards, messaging, notifications, and admin moderation. Building and testing ProConnect end-to-end demonstrates modern full-stack engineering and automated QA."),
        ("7. Problem Statement", "Public third-party social platforms restrict automated testing via CAPTCHA and rate limits. Building an owned, database-backed platform allows deterministic, repeatable end-to-end Selenium testing across all 37 scenarios."),
        ("8. Objectives", "1. Build a responsive React + Flask + SQLite networking platform.\n2. Persist all users, profiles, posts, connections, jobs, messages, and notifications in SQLite.\n3. Automate 37 test cases using Selenium 4, Pytest, POM, and external CSV data.\n4. Generate real HTML, Excel, and Word reports."),
        ("9. Existing System", "Manual testing of multi-role web applications requires repetitive form filling and lacks automated regression evidence."),
        ("10. Proposed System", "ProConnect provides a clean React UI with stable data-testid attributes and a Flask REST API backed by SQLite, verified by an automated 37-test Selenium framework."),
        ("11. System Requirements", "OS: Windows 10/11 | Python 3.10+ | Node.js 20+ | Google Chrome | RAM: 8 GB recommended."),
        ("12. Technology Stack", "Frontend: React.js, Vite, Tailwind CSS, Axios, Lucide React.\nBackend: Python Flask, SQLAlchemy, JWT, Flask-CORS.\nDatabase: SQLite.\nTesting: Selenium WebDriver 4, Pytest, pytest-html, CSV."),
        ("13. System Architecture", "Three-tier architecture: React SPA (127.0.0.1:5173) <-> Flask REST API (127.0.0.1:5000) <-> SQLite Database, driven by Pytest + Selenium POM tests."),
        ("14. Use Case Diagram", "Actors: Guest (Register, Login), Member (Feed, Profile, Network, Jobs, Messaging, Notifications, Logout), Admin (Dashboard, User & Job Management)."),
        ("15. Database ER Diagram", "Users (1:1 Profiles, 1:N Posts, 1:N Skills, 1:N Education, 1:N Experience), Posts (1:N Likes, 1:N Comments), Jobs (1:N JobApplications), Connections, Messages, Notifications."),
        ("16. Database Design", "13 normalized SQLAlchemy tables stored in backend/database/proconnect.db with foreign-key constraints and unique constraints on Likes and JobApplications."),
        ("17. Frontend Implementation", "10 React pages in frontend/src/pages/ styled with Tailwind CSS and instrumented with data-testid attributes."),
        ("18. Backend Implementation", "Modular Flask blueprints in backend/routes/ with JWT authentication and Werkzeug password hashing."),
        ("19. Selenium Architecture", "Visible Chrome WebDriver 4 via Selenium Manager, explicit WebDriverWait helpers, external CSV readers, and screenshot capture hooks."),
        ("20. Page Object Model", "9 Page Object classes (LoginPage, RegisterPage, HomePage, ProfilePage, NetworkPage, JobsPage, MessagingPage, NotificationsPage, AdminPage) inheriting from BasePage."),
    ]
    for title, body in chapters:
        _heading(doc, title)
        doc.add_paragraph(body)

    # 21. Test Case Design
    _heading(doc, "21. Test Case Design")
    t1 = doc.add_table(rows=1, cols=4)
    t1.style = "Table Grid"
    t1.rows[0].cells[0].text = "Test ID"
    t1.rows[0].cells[1].text = "Scenario"
    t1.rows[0].cells[2].text = "Test Data"
    t1.rows[0].cells[3].text = "Expected Result"
    for s in TEST_SPECS:
        rc = t1.add_row().cells
        rc[0].text, rc[1].text, rc[2].text, rc[3].text = s["id"], s["scenario"], s["data"], s["exp"]

    # 22. Test Execution
    _heading(doc, "22. Test Execution")
    doc.add_paragraph("Executed via `pytest -v --html=reports/test_report.html --self-contained-html` against live http://127.0.0.1:5173/ and http://127.0.0.1:5000/.")

    # 23. Screenshots
    _heading(doc, "23. Screenshots")
    pngs = sorted(SCREENSHOTS_DIR.glob("*.png")) if SCREENSHOTS_DIR.exists() else []
    doc.add_paragraph(f"Captured {len(pngs)} actual execution screenshots in selenium_testing/reports/screenshots/.")
    for png in pngs[:8]:
        doc.add_paragraph(png.name)
        try:
            doc.add_picture(str(png), width=Inches(5.6))
        except Exception:
            pass

    # 24. Actual Test Results
    _heading(doc, "24. Actual Test Results")
    t2 = doc.add_table(rows=1, cols=4)
    t2.style = "Table Grid"
    t2.rows[0].cells[0].text = "Test ID"
    t2.rows[0].cells[1].text = "Scenario"
    t2.rows[0].cells[2].text = "Status"
    t2.rows[0].cells[3].text = "Actual Result"
    for s in TEST_SPECS:
        r = results.get(s["id"], {})
        rc = t2.add_row().cells
        rc[0].text = s["id"]
        rc[1].text = s["scenario"]
        rc[2].text = r.get("status", "NOT RUN")
        rc[3].text = r.get("actual_result", "Not executed")

    closing = [
        ("25. Advantages", "Full control over test data and database state; deterministic POM locators; end-to-end coverage across 37 test cases."),
        ("26. Limitations", "SQLite is intended for single-node local/academic deployments; production scale would use PostgreSQL."),
        ("27. Conclusion", "ProConnect and its 37-test Selenium framework demonstrate complete full-stack web engineering and automated QA verification."),
        ("28. Future Enhancements", "Docker Compose deployment, WebSocket real-time chat, and CI/CD GitHub Actions integration."),
        ("29. References", "1. React Documentation (https://react.dev)\n2. Flask Documentation (https://flask.palletsprojects.com)\n3. Selenium WebDriver (https://www.selenium.dev/documentation/)\n4. Pytest Documentation (https://docs.pytest.org/)"),
    ]
    for title, body in closing:
        _heading(doc, title)
        doc.add_paragraph(body)

    doc.save(DOCS_DIR / "project_documentation.docx")


if __name__ == "__main__":
    generate_excel()
    generate_word()
    print(f"Generated Excel and Word documentation in {DOCS_DIR}")

"""Generates Excel test-case/result workbooks and the 24-chapter Word project report."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

from config.config import (
    BASE_DIR,
    DOCUMENTATION_DIR,
    RESULTS_JSON_PATH,
    SCREENSHOTS_DIR,
)


TEST_CASE_SPECS: List[Dict[str, str]] = [
    {
        "test_id": "TC01",
        "scenario": "Open LinkedIn website",
        "preconditions": "Internet connection available; Chrome browser installed.",
        "steps": "1. Launch Chrome WebDriver.\n2. Read website_url from login_data.csv.\n3. Navigate to URL and verify page title.",
        "test_data": "website_url=https://www.linkedin.com/",
        "expected": "Website loads successfully with LinkedIn in title.",
    },
    {
        "test_id": "TC02",
        "scenario": "Navigate to login page",
        "preconditions": "LinkedIn public homepage is accessible.",
        "steps": "1. Open LinkedIn homepage.\n2. Click Sign In or navigate to login_url.\n3. Verify username & password inputs are visible.",
        "test_data": "login_url=https://www.linkedin.com/login",
        "expected": "Login page appears with email and password fields.",
    },
    {
        "test_id": "TC03",
        "scenario": "Invalid login validation",
        "preconditions": "User is on the LinkedIn login page.",
        "steps": "1. Enter controlled invalid credentials from login_data.csv.\n2. Click Sign in once.\n3. Verify validation error or security checkpoint.",
        "test_data": "username=invalid_user@example.com, password=InvalidPass@12345",
        "expected": "Appropriate validation error appears (or safe checkpoint detection).",
    },
    {
        "test_id": "TC04",
        "scenario": "Authorized user login",
        "preconditions": "Authorized account credentials or --manual-login checkpoint.",
        "steps": "1. Open login page.\n2. Sign in with authorized account or complete manual checkpoint.\n3. Verify authenticated global nav / feed.",
        "test_data": "login_data.csv (TC04)",
        "expected": "User reaches authenticated LinkedIn feed.",
    },
    {
        "test_id": "TC05",
        "scenario": "Open profile",
        "preconditions": "User is authenticated on LinkedIn.",
        "steps": "1. Open Me menu -> View Profile.\n2. Verify /in/ URL and profile heading.",
        "test_data": "profile_data.csv (TC05)",
        "expected": "Profile page loads successfully.",
    },
    {
        "test_id": "TC06",
        "scenario": "Verify profile information",
        "preconditions": "User profile page is loaded.",
        "steps": "1. Check Profile Header, About, Experience, Education, and Edit Profile button visibility.",
        "test_data": "profile_data.csv (TC06*)",
        "expected": "Profile elements and edit option are visible.",
    },
    {
        "test_id": "TC07",
        "scenario": "Search Python Developer jobs",
        "preconditions": "LinkedIn Jobs page is accessible.",
        "steps": "1. Read job_title & location from job_search_data.csv.\n2. Open Jobs search.\n3. Verify job cards, titles, and company names.",
        "test_data": "job_title=Python Developer, location=Bengaluru",
        "expected": "Relevant job results, titles, and companies appear.",
    },
    {
        "test_id": "TC08",
        "scenario": "Search jobs by location",
        "preconditions": "LinkedIn Jobs page is accessible.",
        "steps": "1. Search Data Analyst in Bengaluru.\n2. Verify location-based job cards appear.",
        "test_data": "job_title=Data Analyst, location=Bengaluru",
        "expected": "Location-based job results appear.",
    },
    {
        "test_id": "TC09",
        "scenario": "Apply job filters",
        "preconditions": "Job search results are displayed.",
        "steps": "1. Search Software Engineer in India.\n2. Apply Date Posted -> Past week filter.\n3. Verify filtered results appear.",
        "test_data": "job_title=Software Engineer, location=India, filter=Past week",
        "expected": "Filtered job results appear.",
    },
    {
        "test_id": "TC10",
        "scenario": "Search people",
        "preconditions": "User is authenticated on LinkedIn.",
        "steps": "1. Navigate to People search with keyword from people_search_data.csv.\n2. Verify result cards and profile names.",
        "test_data": "search_keyword=Software Engineer",
        "expected": "Matching people results and profile names appear.",
    },
    {
        "test_id": "TC11",
        "scenario": "Open notifications",
        "preconditions": "User is authenticated on LinkedIn.",
        "steps": "1. Navigate to notifications_url.\n2. Verify page loads and notification elements or empty state appear.",
        "test_data": "notifications_data.csv (TC11)",
        "expected": "Notifications page loads with notification elements.",
    },
    {
        "test_id": "TC12",
        "scenario": "Logout",
        "preconditions": "User is authenticated on LinkedIn.",
        "steps": "1. Open Me menu.\n2. Click Sign Out.\n3. Verify unauthenticated state.",
        "test_data": "login_data.csv (TC12)",
        "expected": "User is logged out and unauthenticated state appears.",
    },
]


def _load_actual_results() -> Dict[str, Dict[str, Any]]:
    if not RESULTS_JSON_PATH.exists():
        return {}
    data = json.loads(RESULTS_JSON_PATH.read_text(encoding="utf-8"))
    return {t.get("test_id", ""): t for t in data.get("tests", [])}


def _style_excel_header(ws, headers: List[str]) -> None:
    ws.append(headers)
    header_fill = PatternFill(start_color="0A66C2", end_color="0A66C2", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=11)
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def generate_excel_workbooks() -> None:
    """Create test_cases.xlsx and test_execution_results.xlsx in documentation/."""
    DOCUMENTATION_DIR.mkdir(parents=True, exist_ok=True)
    actual_map = _load_actual_results()

    # 1. test_cases.xlsx
    wb_cases = openpyxl.Workbook()
    ws_cases = wb_cases.active
    ws_cases.title = "Test Cases"
    headers = [
        "Test ID",
        "Test Scenario",
        "Preconditions",
        "Test Steps",
        "Test Data",
        "Expected Result",
        "Actual Result",
        "Status",
    ]
    _style_excel_header(ws_cases, headers)

    # 2. test_execution_results.xlsx
    wb_res = openpyxl.Workbook()
    ws_res = wb_res.active
    ws_res.title = "Execution Results"
    _style_excel_header(
        ws_res,
        [
            "Test ID",
            "Test Scenario",
            "Expected Result",
            "Actual Result",
            "Status",
            "Duration (s)",
            "Screenshot",
        ],
    )

    for spec in TEST_CASE_SPECS:
        tid = spec["test_id"]
        res = actual_map.get(tid, {})
        actual_text = res.get("actual_result", "Not executed yet")
        status_text = res.get("status", "NOT RUN")
        duration_val = res.get("duration", 0.0)
        screenshot_val = res.get("screenshot", "")

        ws_cases.append(
            [
                tid,
                spec["scenario"],
                spec["preconditions"],
                spec["steps"],
                spec["test_data"],
                spec["expected"],
                actual_text,
                status_text,
            ]
        )
        ws_res.append(
            [
                tid,
                spec["scenario"],
                spec["expected"],
                actual_text,
                status_text,
                duration_val,
                screenshot_val,
            ]
        )

    for ws in (ws_cases, ws_res):
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(vertical="top", wrap_text=True)
        for col in ws.columns:
            max_len = max(len(str(c.value or "")) for c in col)
            ws.column_dimensions[col[0].column_letter].width = min(max(max_len + 4, 14), 45)

    wb_cases.save(DOCUMENTATION_DIR / "test_cases.xlsx")
    wb_res.save(DOCUMENTATION_DIR / "test_execution_results.xlsx")


def _add_heading(doc: docx.Document, text: str, level: int = 1) -> None:
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(10, 102, 194)


def generate_word_documentation() -> None:
    """Create the 24-chapter college mini-project report in documentation/."""
    DOCUMENTATION_DIR.mkdir(parents=True, exist_ok=True)
    actual_map = _load_actual_results()
    doc = docx.Document()

    # 1. Cover Page
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title_p.add_run("\n\nLINKEDIN – WEB APPLICATION AUTOMATION TESTING\nUSING SELENIUM WEBDRIVER\n")
    r.bold = True
    r.font.size = Pt(20)
    r.font.color.rgb = RGBColor(10, 102, 194)

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.add_run(
        "A Mini-Project Report Submitted in Partial Fulfillment of the Requirements\n"
        "for the Degree of [Enter Degree / Branch Name]\n\n"
        "Submitted by:\n[Student Name] ([Roll / USN Number])\n\n"
        "Under the Guidance of:\n[Faculty Guide Name, Designation]\n\n"
        "[Department Name]\n[College / University Name]\n"
        f"Academic Year: {datetime.now().year}"
    )
    doc.add_page_break()

    # 2. Certificate Placeholder
    _add_heading(doc, "2. Certificate")
    doc.add_paragraph(
        "[PLACEHOLDER FOR OFFICIAL COLLEGE CERTIFICATE]\n"
        "This is to certify that the mini-project entitled 'LinkedIn – Web Application Automation "
        "Testing Using Selenium WebDriver' has been carried out by [Student Name] ([Roll Number]) "
        "under the supervision of [Guide Name] during the academic year [Year].\n\n"
        "Signature of Guide: ___________________     Signature of HOD: ___________________"
    )
    doc.add_page_break()

    # 3. Declaration
    _add_heading(doc, "3. Declaration")
    doc.add_paragraph(
        "I hereby declare that the project work entitled 'LinkedIn – Web Application Automation "
        "Testing Using Selenium WebDriver' submitted to [College Name] is a record of an original "
        "work done by me under the guidance of [Guide Name]. All test execution results and "
        "screenshots included in this report reflect actual automated runs performed on the live "
        "LinkedIn web application."
    )

    # 4. Acknowledgement
    _add_heading(doc, "4. Acknowledgement")
    doc.add_paragraph(
        "I express my sincere gratitude to [Guide Name], [HOD Name], and the Department of "
        "[Department Name] at [College Name] for their guidance, encouragement, and support "
        "throughout the development and testing of this automation framework."
    )

    # 5. Abstract
    _add_heading(doc, "5. Abstract")
    doc.add_paragraph(
        "This mini-project implements an end-to-end automated web testing framework for the "
        "real-world LinkedIn web application (https://www.linkedin.com/) using Python 3, Selenium "
        "WebDriver 4, Pytest, and the Page Object Model (POM) design pattern. All test inputs—such "
        "as URLs, search keywords, locations, expected messages, and placeholders for authorized "
        "credentials—are decoupled from test scripts using external CSV files. The framework covers "
        "six functional modules (Login, Profile, Job Search, People Search, Notifications, and Logout) "
        "across 12 automated test cases (TC01–TC12), captures execution screenshots, writes structured "
        "logs, and generates both pytest-html reports and a custom LinkedIn-themed HTML dashboard."
    )

    # 6-14 Chapters
    chapters = [
        (
            "6. Introduction",
            "Modern web applications such as LinkedIn undergo frequent UI and feature updates. "
            "Manual regression testing of core user journeys is time-consuming and error-prone. "
            "Selenium WebDriver combined with Pytest enables repeatable, deterministic browser "
            "automation that validates real user interactions in Google Chrome.",
        ),
        (
            "7. Problem Statement",
            "Testing a dynamic, real-world social networking platform manually across login, "
            "profile verification, job search, people search, notifications, and logout modules "
            "requires significant effort and lacks automated evidence. Furthermore, hardcoding test "
            "inputs inside scripts makes maintenance difficult when test scenarios expand.",
        ),
        (
            "8. Objectives",
            "1. Automate WebDriver session creation and cleanup via Pytest fixtures.\n"
            "2. Navigate to https://www.linkedin.com/ and locate elements using stable selectors.\n"
            "3. Parameterize all test inputs through external CSV files.\n"
            "4. Implement the Page Object Model (POM) for maintainability.\n"
            "5. Validate outcomes with explicit waits and Pytest assertions.\n"
            "6. Produce honest PASS/FAIL/SKIPPED reports, screenshots, and execution logs.",
        ),
        (
            "9. Existing System",
            "In a traditional manual testing workflow, a QA tester opens Chrome, types URLs and "
            "search queries manually, visually inspects results, and records outcomes in spreadsheets. "
            "This approach is slow, non-repeatable, and prone to human oversight.",
        ),
        (
            "10. Proposed System",
            "The proposed system is a modular Python + Selenium 4 + Pytest automation framework "
            "organized around Page Objects, external CSV test data, explicit WebDriverWait helpers, "
            "automatic screenshot capture, and dynamic HTML/Excel reporting. It respects LinkedIn's "
            "security boundaries by providing a manual login checkpoint rather than bypassing CAPTCHA/MFA.",
        ),
        (
            "11. Software and Hardware Requirements",
            "Software Requirements:\n"
            "- OS: Windows 10 / 11\n- Language: Python 3.10+\n- Libraries: selenium>=4.20.0, "
            "pytest>=8.0.0, pytest-html>=4.1.1, openpyxl, python-docx\n- Browser: Google Chrome\n"
            "- IDE: Visual Studio Code\n\n"
            "Hardware Requirements:\n"
            "- Processor: Intel Core i3 / AMD Ryzen 3 or higher\n- RAM: 4 GB minimum (8 GB recommended)\n"
            "- Storage: 500 MB free disk space\n- Network: Active broadband internet connection",
        ),
        (
            "12. Technologies Used",
            "- Python 3: Core programming language.\n"
            "- Selenium WebDriver 4 & Selenium Manager: Browser automation and automatic driver resolution.\n"
            "- Pytest & pytest-html: Test execution, fixtures, markers, and HTML reporting.\n"
            "- CSV Module: External data-driven test input loading.\n"
            "- OpenPyXL & python-docx: Automated generation of Excel and Word artifacts.",
        ),
        (
            "13. System Architecture",
            "The framework follows a layered Page Object Model (POM) architecture:\n"
            "1. Configuration Layer (config/config.py)\n"
            "2. External Test Data Layer (test_data/*.csv)\n"
            "3. Utilities Layer (driver_factory.py, waits.py, csv_reader.py, screenshot.py, logger.py)\n"
            "4. Page Object Layer (base_page.py, login_page.py, home_page.py, profile_page.py, "
            "jobs_page.py, people_search_page.py, notifications_page.py)\n"
            "5. Test Execution Layer (conftest.py, tests/test_*.py)\n"
            "6. Reporting Layer (reports/test_report.html, reports/dashboard.html, documentation/*.xlsx)",
        ),
        (
            "14. Project Folder Structure",
            "LinkedIn_Automation_Testing/ contains config/, test_data/, pages/, tests/, utilities/, "
            "reports/ (with screenshots/), documentation/, conftest.py, pytest.ini, requirements.txt, "
            "README.md, and run_tests.py.",
        ),
    ]
    for title, body in chapters:
        _add_heading(doc, title)
        doc.add_paragraph(body)

    # 15. Test Case Design
    _add_heading(doc, "15. Test Case Design")
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    hdr[0].text = "Test ID"
    hdr[1].text = "Test Scenario"
    hdr[2].text = "Test Data"
    hdr[3].text = "Expected Result"
    for spec in TEST_CASE_SPECS:
        row_cells = table.add_row().cells
        row_cells[0].text = spec["test_id"]
        row_cells[1].text = spec["scenario"]
        row_cells[2].text = spec["test_data"]
        row_cells[3].text = spec["expected"]

    # 16. Test Execution Methodology
    _add_heading(doc, "16. Test Execution Methodology")
    doc.add_paragraph(
        "Tests are executed via Pytest. Each unauthenticated test receives a clean Chrome WebDriver "
        "instance from the `driver` fixture. Authenticated modules use `auth_driver`, which supports "
        "authorized test credentials or `--manual-login` human verification checkpoints. All waits "
        "use explicit `WebDriverWait` conditions; no hardcoded `time.sleep()` calls are used."
    )

    # 17. Selenium WebDriver Implementation
    _add_heading(doc, "17. Selenium WebDriver Implementation")
    doc.add_paragraph(
        "WebDriver instances are created in `utilities/driver_factory.py` using Selenium 4's "
        "Selenium Manager (`webdriver.Chrome(options=options)`). Each Page Object inherits from "
        "`BasePage` (`pages/base_page.py`), which centralizes navigation, explicit visibility waits, "
        "fallback locator resolution, and safe text extraction."
    )

    # 18. Screenshots of Execution
    _add_heading(doc, "18. Screenshots of Execution")
    pngs = sorted(SCREENSHOTS_DIR.glob("*.png")) if SCREENSHOTS_DIR.exists() else []
    if pngs:
        doc.add_paragraph(f"Captured {len(pngs)} actual execution screenshot(s):")
        for png in pngs[:6]:
            doc.add_paragraph(f"Screenshot: {png.name}")
            try:
                doc.add_picture(str(png), width=Inches(5.8))
            except Exception:
                doc.add_paragraph(f"(Unable to embed {png.name})")
    else:
        doc.add_paragraph("No execution screenshots found yet. Run pytest to capture screenshots.")

    # 19. Test Results
    _add_heading(doc, "19. Test Results")
    res_table = doc.add_table(rows=1, cols=4)
    res_table.style = "Table Grid"
    rh = res_table.rows[0].cells
    rh[0].text = "Test ID"
    rh[1].text = "Scenario"
    rh[2].text = "Status"
    rh[3].text = "Actual Result"
    for spec in TEST_CASE_SPECS:
        tid = spec["test_id"]
        r_data = actual_map.get(tid, {})
        rc = res_table.add_row().cells
        rc[0].text = tid
        rc[1].text = spec["scenario"]
        rc[2].text = r_data.get("status", "NOT RUN")
        rc[3].text = r_data.get("actual_result", "Not executed yet")

    # 20-24 Chapters
    closing = [
        (
            "20. Advantages",
            "- Clean separation of locators, page actions, test data, and assertions.\n"
            "- Easy to update when LinkedIn modifies UI selectors.\n"
            "- Zero hardcoded test data inside Python test functions.\n"
            "- Automatic screenshot evidence and dual HTML reporting.",
        ),
        (
            "21. Limitations",
            "- LinkedIn enforces bot detection, CAPTCHA, and 2FA on automated logins; therefore "
            "authenticated modules require an authorized session or manual login checkpoint.\n"
            "- Dynamic A/B UI variations on LinkedIn may occasionally require locator updates.",
        ),
        (
            "22. Conclusion",
            "The LinkedIn Web Application Automation Testing framework successfully demonstrates "
            "professional Selenium WebDriver 4 + Pytest + POM engineering practices for a real-world "
            "web application, delivering verifiable results, screenshots, and academic documentation.",
        ),
        (
            "23. Future Enhancements",
            "- Cross-browser execution on Microsoft Edge and Mozilla Firefox.\n"
            "- CI/CD integration using GitHub Actions for public smoke tests.\n"
            "- Browser profile / cookie persistence for authorized staging environments.",
        ),
        (
            "24. References",
            "1. Selenium WebDriver Documentation: https://www.selenium.dev/documentation/\n"
            "2. Pytest Documentation: https://docs.pytest.org/\n"
            "3. pytest-html Documentation: https://pytest-html.readthedocs.io/\n"
            "4. LinkedIn Web Application: https://www.linkedin.com/",
        ),
    ]
    for title, body in closing:
        _add_heading(doc, title)
        doc.add_paragraph(body)

    doc.save(DOCUMENTATION_DIR / "project_documentation.docx")


if __name__ == "__main__":
    generate_excel_workbooks()
    generate_word_documentation()
    print(f"Generated documentation in {DOCUMENTATION_DIR}")

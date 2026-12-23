# ProConnect – Professional Networking Platform + Selenium Automation Testing

A complete full-stack **LinkedIn-inspired Professional Networking Platform** built with **React + Vite + Tailwind CSS + Python Flask + SQLite**, paired with a **37-test-case Selenium WebDriver 4 + Pytest + Page Object Model (POM)** automation framework.

---

## 1. Tech Stack

- **Frontend:** React.js, Vite, Tailwind CSS, React Router, Axios, Lucide React
- **Backend:** Python Flask, Flask-SQLAlchemy, Flask-JWT-Extended, Flask-CORS
- **Database:** SQLite (`backend/database/proconnect.db`)
- **Automation Testing:** Python Selenium WebDriver 4, Pytest, pytest-html, External CSV test data

---

## 2. Project Folder Structure

```text
ProConnect_Mini_Project/
├── backend/
│   ├── app/
│   ├── models/
│   ├── routes/
│   ├── database/
│   ├── config.py
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── selenium_testing/
│   ├── pages/
│   ├── tests/
│   ├── test_data/
│   ├── utilities/
│   ├── reports/
│   ├── conftest.py
│   ├── pytest.ini
│   └── requirements.txt
├── documentation/
│   ├── project_documentation.docx
│   ├── test_cases.xlsx
│   └── test_execution_results.xlsx
├── screenshots/
├── README.md
└── start_project.bat
```

---

## 3. Installation & Startup

### Step 1: Install Backend & Testing Dependencies
```powershell
cd ProConnect_Mini_Project\backend
pip install -r requirements.txt

cd ..\selenium_testing
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies
```powershell
cd ..\frontend
npm install
```

### Step 3: Start Backend & Frontend
- **Option A (Windows Batch File):** Double-click `start_project.bat`
- **Option B (Two Terminals):**
  - Terminal 1: `cd ProConnect_Mini_Project\backend && python run.py` (runs at `http://127.0.0.1:5000`)
  - Terminal 2: `cd ProConnect_Mini_Project\frontend && npm run dev` (runs at `http://127.0.0.1:5173`)

---

## 4. Seeded Test Accounts

| Role | Email | Password |
|---|---|---|
| Admin | `admin@proconnect.local` | `Admin@123` |
| Member | `aarav@proconnect.local` | `Test@1234` |
| Member | `priya@proconnect.local` | `Test@1234` |
| Member | `rohan@proconnect.local` | `Test@1234` |
| Member | `sneha@proconnect.local` | `Test@1234` |

---

## 5. Running the Selenium Automation Suite (37 Test Cases)

Ensure both the Flask backend (`127.0.0.1:5000`) and Vite frontend (`127.0.0.1:5173`) are running, then execute:

```powershell
cd ProConnect_Mini_Project\selenium_testing
pytest -v --html=reports/test_report.html --self-contained-html
```

### Viewing Reports & Screenshots
- **Pytest HTML Report:** `selenium_testing/reports/test_report.html`
- **Custom Dark-Blue Dashboard:** `selenium_testing/reports/dashboard.html`
- **Screenshots:** `selenium_testing/reports/screenshots/` and `screenshots/`
- **College Documentation:** `documentation/project_documentation.docx`, `documentation/test_cases.xlsx`, `documentation/test_execution_results.xlsx`

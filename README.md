# Employee Leave and Attendance System (ELAS)

Academic Software Engineering prototype.

## Run the project
- Offline: open index.html in Chrome or Edge. No installation is required.
- Backend: extract the ZIP and double-click START.bat on Windows with Python 3 installed. Open http://127.0.0.1:8000 and keep the terminal open. SQLite is created automatically. No external packages are required.

## Demo accounts
Employee: EMP001 / emp123
Administrator: ADMIN / admin123
New employees can create an account and then sign in.

## Features
Employee attendance, leave requests, leave balance and history; administrator employee registration and editing, leave approval and reports with CSV export.

## Submission
Upload the project source files to a public GitHub repository named ELAS. Enable GitHub Pages from the main branch, root folder, for the browser demo. Verify the repository URL in ELAS.txt after renaming the repository and before submission.

## Limitations
GitHub Pages and offline mode use browser storage. The local Python server stores prototype data in SQLite. The backend uses a shared JSON state record and does not enforce production-grade authentication or authorization. Use fictional data only. Leave allowances: Casual 12, Sick 10, Annual 15 days. The revised offline edition starts with fresh sample data.

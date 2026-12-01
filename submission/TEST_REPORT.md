# Test Report

## Automated Django Tests

- Date: 2026-12-01
- Command: `python manage.py test departments students -v 2`
- Database: MySQL `student_management_db`
- Result: 12 tests passed.

## Browser testing performed

- Dashboard loaded dynamic live totals.
- Department creation persisted in MySQL.
- Department table displayed the created department and student count.
- Student registration loaded the active department dropdown dynamically.
- Student creation persisted and appeared in the student table.
- Dashboard refreshed with live department and student totals.
- Final screenshots are stored in `screenshots/`:
  - `01-dashboard.png` — dynamic dashboard and KPI cards
  - `02-department-list.png` — department table and CRUD controls
  - `03-add-department.png` — complete department form
  - `04-student-list.png` — populated student table and status badges
  - `05-student-search.png` — student search workflow

## Schema verification

MySQL verification confirmed:

- Department and Student tables
- Primary keys
- Department and Student unique keys
- Student-to-Department foreign key with protection behavior
- Student percentage CHECK constraint

## Postman

Import `postman/collection.json`. Set `baseUrl`, `departmentId` and `studentId` variables as needed.

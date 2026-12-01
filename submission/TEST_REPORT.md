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
- Dashboard refreshed from 0 to 1 department and 1 active student.
- Screenshots captured for dashboard, departments, students and registration form.

## Schema verification

MySQL verification confirmed:

- Department and Student tables
- Primary keys
- Department and Student unique keys
- Student-to-Department foreign key with protection behavior
- Student percentage CHECK constraint

## Postman

Import `postman/collection.json`. Set `baseUrl`, `departmentId` and `studentId` variables as needed.

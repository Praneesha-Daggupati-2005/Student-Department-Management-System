# Student & Department Management System

A complete two-project Django administration application backed by MySQL.

## Structure

- `backend/` — Django 6 REST API, models, migrations and MySQL
- `client/` — Independent Django UI, templates, CSS and JavaScript Fetch API
- `postman/collection.json` — Importable API test collection
- `screenshots/` — Browser evidence

## Prerequisites

- Python 3.13 or a supported Python 3 version
- MySQL Server 9.x
- Git
- Visual Studio Code
- Postman

## Database setup

1. Start MySQL.
2. In MySQL Workbench create:

```sql
CREATE DATABASE student_management_db;
CREATE USER 'student_app'@'localhost' IDENTIFIED BY 'your-password';
GRANT ALL PRIVILEGES ON student_management_db.* TO 'student_app'@'localhost';
FLUSH PRIVILEGES;
```

3. Copy `backend/.env.example` to `backend/.env` and enter the real local password.

## Install and run

Open the workspace root in VS Code. In PowerShell:

```powershell
cd c:\Users\prane\Desktop\StudentDepartmentManagement
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r submission\backend\requirements.txt
python -m pip install -r submission\client\requirements.txt
```

Apply migrations:

```powershell
cd submission\backend
python manage.py makemigrations
python manage.py makemigrations departments
python manage.py makemigrations students
python manage.py migrate
python manage.py test departments students -v 2
python manage.py runserver 127.0.0.1:8000
```

Start a second terminal:

```powershell
cd c:\Users\prane\Desktop\StudentDepartmentManagement
.\.venv\Scripts\Activate.ps1
cd submission\client
Copy-Item .env.example .env
python manage.py runserver 127.0.0.1:8001
```

Open:

- Client: http://127.0.0.1:8001/
- API: http://127.0.0.1:8000/api/dashboard/summary/

## Counting rules

- `active_students` means only `student_status='Active'`.
- `inactive_students` means only `student_status='Inactive'`.
- Graduated students are neither active nor inactive.
- `total_students` includes all three statuses.

## Department deactivation rule

- New students and transfers may use active departments only.
- An existing student may keep an unchanged department after it becomes inactive.
- A student can only be transferred to an active department.
- Departments linked to students are protected and cannot be deleted.

## API

See backend README and Postman collection.

## Testing

Django tests cover valid creation, duplicates, malformed fields, dates, ages, percentage, inactive departments, protected deletion, transfer, search/filter and dashboard calculations.

## Git workflow

```powershell
cd c:\Users\prane\Desktop\StudentDepartmentManagement
git init
git checkout -b feature/student-management-system
git add .
git commit -m "Complete student department management system"
git push -u origin feature/student-management-system
git checkout main
git merge feature/student-management-system
git push origin main
git rev-parse HEAD
```

Do not push until the GitHub repository is created and your remote is configured. Never commit `.env`, virtual environments or database files.

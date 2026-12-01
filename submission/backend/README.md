# StudentManagementProject

Django REST Framework backend for the Student & Department Management System.

## Database

MySQL database: `student_management_db`. The backend is the only project that opens a database connection.

```powershell
cd submission\backend
..\..\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
python manage.py makemigrations
python manage.py makemigrations departments
python manage.py makemigrations students
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

Enter MySQL credentials in the ignored local `.env` file. Never commit `.env`.

## API

- `GET, POST /api/departments/`
- `GET, PUT, PATCH, DELETE /api/departments/{id}/`
- `GET /api/departments/{id}/students/`
- `GET, POST /api/students/`
- `GET, PUT, PATCH, DELETE /api/students/{id}/`
- `GET /api/dashboard/summary/`

Department search/filter: `?search=CSE&is_active=true`.
Student search/filter: `?search=Asha&department=1&status=Active`.

## Tests

```powershell
python manage.py test departments students -v 2
```

# StudentManagementClient

Separate Django client project for the Student & Department Management System. It has no Student or Department models and no MySQL connection. All data is requested through JavaScript Fetch API calls to the backend.

## Run

```powershell
cd submission\client
..\..\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
python manage.py runserver 127.0.0.1:8001
```

Open http://127.0.0.1:8001/

Set `API_BASE_URL=http://127.0.0.1:8000/api` in `.env`.

## Pages

- `/` dashboard
- `/departments/`
- `/departments/add/`
- `/departments/{id}/edit/`
- `/students/`
- `/students/add/`
- `/students/{id}/edit/`

The interface uses external CSS and JavaScript and has loading, empty, success, error, confirmation and field-validation states.

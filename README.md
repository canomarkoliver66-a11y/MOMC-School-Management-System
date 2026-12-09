# MOMC School Management System

A Django project combining **Student Management** and **Teacher Management** with one authenticated login and a PostgreSQL database.

## Features

- Login and logout using Django authentication
- Dashboard with student and teacher totals
- Student records: add, view, edit, search, and delete
- Teacher records: add, view, edit, search, and delete
- PostgreSQL database configuration
- Django admin site

## 1. Requirements

- Python 3.10 or newer
- PostgreSQL and pgAdmin 4
- Visual Studio Code (recommended)

## 2. Create the PostgreSQL database in pgAdmin 4

1. Open pgAdmin 4 and connect to your PostgreSQL server.
2. Right-click **Databases** → **Create** → **Database**.
3. Set the database name to `school_management_db`.
4. Set the owner to `postgres` (or the PostgreSQL user you will use).
5. Save.

The Django project creates its own application tables when you run migrations. Do not manually create the student or teacher tables.

## 3. Open the project in VS Code

1. Extract `MOMC_School_Management_System.zip`.
2. In VS Code choose **File → Open Folder**.
3. Select the extracted `MOMC_School_Management_System` folder.
4. Open **Terminal → New Terminal**.

## 4. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

## 5. Install packages

```bash
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

## 6. Set PostgreSQL connection details

In PowerShell, set the values for the current terminal session (replace the password):

```powershell
$env:DB_NAME="school_management_db"
$env:DB_USER="postgres"
$env:DB_PASSWORD="YOUR_POSTGRESQL_PASSWORD"
$env:DB_HOST="127.0.0.1"
$env:DB_PORT="5432"
```

In Command Prompt, use:

```bat
set DB_NAME=school_management_db
set DB_USER=postgres
set DB_PASSWORD=YOUR_POSTGRESQL_PASSWORD
set DB_HOST=127.0.0.1
set DB_PORT=5432
```

Keep the same terminal open while running Django. The project does not store your PostgreSQL password in source code.

## 7. Create database tables

Run these commands in the VS Code terminal, from the folder containing `manage.py`:

```bash
py manage.py makemigrations records
py manage.py migrate
```

You should see Django create the authentication tables and the `records_student` and `records_teacher` tables.

## 8. Create your login account

```bash
py manage.py createsuperuser
```

Enter a username, email (optional), and password when prompted. This account can log in to the school management website and the Django admin.

## 9. Start the website

```bash
py manage.py runserver
```

Open:

- Main system: http://127.0.0.1:8000/
- Login: http://127.0.0.1:8000/accounts/login/
- Django admin: http://127.0.0.1:8000/admin/

Log in with the superuser credentials you created. Use the navigation links to manage students and teachers.

## 10. Verify data in pgAdmin 4

Open the `school_management_db` database → **Schemas** → **public** → **Tables**. You should see tables including:

- `records_student`
- `records_teacher`
- `auth_user`
- `django_migrations`

To inspect saved records, open Query Tool and run:

```sql
SELECT * FROM records_student ORDER BY id;
SELECT * FROM records_teacher ORDER BY id;
```

The records entered through the website are saved in PostgreSQL when the website is configured and running with the database environment variables above.

## Troubleshooting

- **`password authentication failed`**: check `DB_USER` and `DB_PASSWORD`; use the password for the PostgreSQL role, not your Windows password.
- **`connection refused`**: make sure the PostgreSQL service is running and `DB_HOST`/`DB_PORT` are correct.
- **`database "school_management_db" does not exist`**: create it in pgAdmin first.
- **`No module named psycopg`**: activate the virtual environment and run `py -m pip install -r requirements.txt`.
- **Tables are missing**: from the folder containing `manage.py`, run `py manage.py makemigrations records` and `py manage.py migrate`.
- **Login fails**: create an account with `py manage.py createsuperuser`.

## Notes

This is a development/learning project. Before public deployment, set a secure `DJANGO_SECRET_KEY`, turn `DJANGO_DEBUG` off, configure `ALLOWED_HOSTS`, use HTTPS, and review Django's deployment checklist.

# Mini ERP Backend API

## 1. Project Title and Description

Mini ERP Backend API is a modular Django REST Framework system for:

- Account authentication (register, login, logout, profile)
- HR management (departments, positions, employees)
- Leave management (request, approve, reject)
- Attendance management (attendance records)

It also provides OpenAPI schema generation and interactive API docs through Swagger UI.

## 2. Technologies Used

Django==4.2
django-filter==23.1
djangorestframework==3.16.1
drf-spectacular==0.27.0
inflection==0.5.1
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
pillow==12.1.1

## 3. Setup Instructions

1. Clone the repository and move into the project folder:
   git clone https://github.com/yared-abera/Mini-ERP-Django-REST-backend.git
   cd mini_erp

2. Create and activate a virtual environment:
   python -m venv erp_env

# Windows

erp_env\Scripts\activate

# macOS/Linux

source erp_env/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Apply database migrations:
   python manage.py makemigrations
   python manage.py migrate

5. (Optional) Create an admin user:
   python manage.py createsuperuser

## 4. Running the Server

python manage.py runserver

Default local URL: http://127.0.0.1:8000/

## 5. API Endpoint List

Base URL: http://127.0.0.1:8000/api/

| Module     | Method                  | Endpoint                            | Description                              | Auth |
| ---------- | ----------------------- | ----------------------------------- | ---------------------------------------- | ---- |
| Accounts   | POST                    | /api/auth/register/                 | Register new user and return token       | No   |
| Accounts   | POST                    | /api/auth/login/                    | Login and return token                   | No   |
| Accounts   | POST                    | /api/auth/logout/                   | Logout (delete token)                    | Yes  |
| Accounts   | GET, PATCH, PUT         | /api/auth/me/                       | Current user profile                     | Yes  |
| HR         | GET, POST               | /api/departments/                   | List/Create departments                  | Yes  |
| HR         | GET, PUT, PATCH, DELETE | /api/departments/{id}/              | Retrieve/Update/Delete department        | Yes  |
| HR         | GET, POST               | /api/positions/                     | List/Create positions                    | Yes  |
| HR         | GET, PUT, PATCH, DELETE | /api/positions/{id}/                | Retrieve/Update/Delete position          | Yes  |
| HR         | GET, POST               | /api/employees/                     | List/Create employees                    | Yes  |
| HR         | GET, PUT, PATCH, DELETE | /api/employees/{id}/                | Retrieve/Update/Delete employee          | Yes  |
| HR         | GET                     | /api/employees/{id}/profile/        | Employee full profile                    | Yes  |
| HR         | GET                     | /api/employees/{id}/direct_reports/ | Employee direct reports                  | Yes  |
| HR         | POST                    | /api/employees/{id}/deactivate/     | Deactivate employee                      | Yes  |
| Leave      | GET, POST               | /api/leaves/                        | List/Create leave requests               | Yes  |
| Leave      | GET, PUT, PATCH, DELETE | /api/leaves/{id}/                   | Retrieve/Update/Delete leave request     | Yes  |
| Leave      | POST                    | /api/leaves/{id}/approve/           | Approve leave request                    | Yes  |
| Leave      | POST                    | /api/leaves/{id}/reject/            | Reject leave request                     | Yes  |
| Attendance | GET, POST               | /api/attendance/                    | List/Create attendance records           | Yes  |
| Attendance | GET, PUT, PATCH, DELETE | /api/attendance/{id}/               | Retrieve/Update/Delete attendance record | Yes  |
| Docs       | GET                     | /api/schema/                        | OpenAPI schema                           | No   |
| Docs       | GET                     | /api/docs/                          | Swagger UI                               | No   |
| Docs       | GET                     | /api/redoc/                         | ReDoc UI                                 | No   |

## 6. Running Tests

Run all tests:
python manage.py test

Run only API tests:
python manage.py test tests.test_api

## 7. Swagger Screenshot

Swagger UI: http://127.0.0.1:8000/api/docs/

Add an image named `img.png` at the repository root and this will show here:

![Swagger UI](img.png)

(If you already have a screenshot file, place it at the project root as `img.png`.)

## 8. Environment Variables

Create a .env file in the project root.

You can start quickly by copying the template:
copy .env.example .env

| Key           | Example                   | Purpose                |
| ------------- | ------------------------- | ---------------------- |
| SECRET_KEY    | django-insecure-change-me | Django secret key      |
| DEBUG         | True                      | Development debug mode |
| ALLOWED_HOSTS | 127.0.0.1,localhost       | Allowed hostnames      |

Note: current local setup works with the default SQLite settings in config/settings.py.

## 9. Author

- YARED ABERA
- Email: [yaredoabera7@gmail.com](mailto:yaredoabera7@gmail.com)

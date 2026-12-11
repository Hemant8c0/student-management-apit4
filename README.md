# Student Management API

A beginner-friendly REST API for managing student records, built using **FastAPI, SQLAlchemy, SQLite and Pydantic**.

- **GitHub:** https://github.com/Hemant8c0/student-management-api
- **Live URL:** Not deployed yet. Deploy using the Render steps below, then add your generated URL here.
- **Local Swagger UI:** http://127.0.0.1:8000/docs
- **Local ReDoc:** http://127.0.0.1:8000/redoc

## Features
- Create, list, retrieve, update and delete students (CRUD)
- SQLAlchemy ORM and SQLite storage
- Pydantic request validation (email, age, required fields)
- Unique email address per student
- Auto-generated Swagger UI, ReDoc and OpenAPI schema
- Pagination parameters for listing records

## Project structure
```text
student-management-api/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── sample_data.json
├── render.yaml
├── .gitignore
└── README.md
```

## Run locally

### Windows PowerShell
```powershell
git clone https://github.com/Hemant8c0/student-management-api.git
cd student-management-api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

### macOS / Linux
```bash
git clone https://github.com/Hemant8c0/student-management-api.git
cd student-management-api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Visit `http://127.0.0.1:8000`.

## API endpoints

| Method | Endpoint | Description | Success |
|---|---|---|---|
| GET | `/` | Health/root message | 200 |
| POST | `/students/` | Add a student | 201 |
| GET | `/students/` | List students | 200 |
| GET | `/students/{student_id}` | Fetch one student | 200 |
| PUT | `/students/{student_id}` | Update student fields | 200 |
| DELETE | `/students/{student_id}` | Delete a student | 200 |

### Student fields
| Field | Type | Requirements |
|---|---|---|
| `id` | integer | Auto-generated |
| `name` | string | 2–100 characters |
| `email` | string | Valid email, unique |
| `age` | integer | 16–100 |
| `course` | string | 2–100 characters |

### Create student
`POST /students/`
```json
{
  "name": "Aman Sharma",
  "email": "aman.sharma@example.com",
  "age": 21,
  "course": "Computer Science"
}
```
Example response:
```json
{
  "id": 1,
  "name": "Aman Sharma",
  "email": "aman.sharma@example.com",
  "age": 21,
  "course": "Computer Science"
}
```

### List students
`GET /students/?skip=0&limit=100`

`skip` defaults to 0; `limit` defaults to 100 and must be between 1 and 100.

### Get student
`GET /students/1`

### Update student
`PUT /students/1`
```json
{
  "age": 22,
  "course": "Data Science"
}
```
Only supplied fields are changed.

### Delete student
`DELETE /students/1`

Example response:
```json
{
  "message": "Student deleted successfully",
  "id": 1
}
```

## Sample data
The `sample_data.json` file contains example student objects. Add each one through Swagger UI (`POST /students/`) or a REST client. Emails must be unique.

## Status codes
- `200 OK`: request succeeded
- `201 Created`: student created
- `400 Bad Request`: duplicate email
- `404 Not Found`: student ID not found
- `422 Unprocessable Entity`: invalid input or parameters

## Test using Swagger
1. Run the server.
2. Open `http://127.0.0.1:8000/docs`.
3. Expand an endpoint and click **Try it out**.
4. Paste a sample body or enter an ID.
5. Click **Execute** and inspect status/response.
6. Test create → list → get → update → delete.

## Deployment (Render)
1. Push the project to GitHub, including `render.yaml`.
2. Open Render dashboard and choose **New → Blueprint**.
3. Connect the GitHub repository and select the branch with this project.
4. Review the service configuration and deploy.
5. Copy the public Render URL once deployment succeeds.
6. Test the root route and `/docs`, then update the Live URL above.

**Database note:** SQLite stores data in a local file. On hosts with ephemeral filesystems, records can be lost during restarts or redeployments. For persistent production data, configure a persistent disk or migrate to managed PostgreSQL and set `DATABASE_URL`. Free hosting may sleep when idle.

## Submission
- Repository: https://github.com/Hemant8c0/student-management-api
- Live API: add the URL after deployment
- Documentation: `/docs`, `/redoc`, `/openapi.json`

## Author
**Hemant Banjara** — [GitHub profile](https://github.com/Hemant8c0)

# CodePrince

A local coding practice platform where students solve problems, run submissions and track progress. The API, database and executor image still use the original DSA Forge name.

## Architecture

```mermaid
flowchart LR
    A[React and Vite] --> B[FastAPI]
    B --> C[SQLAlchemy]
    C --> D[SQLite or configured database]
    B -->|Run or submit| E[Docker executor]
    E -->|Result| B
```

[Routes](backend/app/routes.py) · [Request validation](backend/app/schemas.py) · [Database](backend/app/db.py) · [Compose configuration](docker-compose.yml)

## Local setup

Use two PowerShell terminals starting at the repository root. The default SQLite file is relative to the API working directory. Startup seeds the database.

**Terminal 1 · API**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

**Terminal 2 · Web client**

```powershell
cd frontend
npm ci
npm run dev
```

Open [the web client](http://localhost:5173) and [API docs](http://localhost:8000/docs). GET /api/health reports API status and executor availability separately. Without a working Docker executor, code execution can return HTTP 503.

## Checks

**Observed locally** · Four registration schema checks passed. A valid name was trimmed, and the schema rejected an invalid registration number, a weak password and an unsupported section. Run this with Python from the backend directory.

```python
from app.schemas import StudentRegisterIn as Form
from pydantic import ValidationError
data = dict(registration_number="41142000001", full_name=" Demo Student ",
            academic_year="1st year", section="A", department="CSE",
            email="demo@gmail.com", password="DemoOnly!")
assert Form(**data).full_name == "Demo Student"
for change in [dict(registration_number="123"), dict(password="lowercase"), dict(section="E")]:
    try:
        Form(**(data | change))
    except ValidationError:
        continue
    raise AssertionError(change)
```

**Integration checks to run separately** · The [API tests](backend/tests/test_api.py) exercise registration, question visibility and profiles. Use a new PowerShell session at the repository root and a disposable database because tests create records.

```powershell
.\.venv\Scripts\Activate.ps1
$env:DATABASE_URL = "sqlite:///./test-$([guid]::NewGuid()).db"
cd backend
python -m pytest tests -q
cd ../frontend
npm ci
npm run build
```

## Docker Compose demonstration

The Compose file maps different ports from local development. Set a unique ADMIN_PASSWORD and ADMIN_EMAIL in your session before starting. Use a dedicated development machine with Docker running.

```powershell
$env:DATABASE_URL = "sqlite:////app/demo.db"
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://localhost:8001/api/health
```

Check [web on port 5174](http://localhost:5174) and [API on port 8001](http://localhost:8001/docs). Confirm the executor reports docker before testing submissions. Stop with `docker compose down`. The Compose configuration is provided for local use. A successful deployment, full API suite and frontend build have not been independently verified here.

## Execution boundary

The API mounts the host Docker socket to create short-lived executor containers. Treat that access as privileged. Keep this stack off public networks. For public use, separate execution onto isolated hosts and add queueing, rate limits, monitoring and stronger sandboxing.

## Data and import format

The SQLite database is stored at `backend/dsa_forge.db` (or `DATABASE_URL`). Seed data is created automatically on first start. `GET /api/export` returns versioned JSON; `POST /api/import` accepts `{ "version": 1, "questions": [...] }` and validates required fields.

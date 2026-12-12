# ORBIT: AI Agent Workflow Orchestration Platform

ORBIT is a visual platform for creating and running workflows that combine AI agents with regular processing steps.

Users can build workflows by adding nodes, connecting them, configuring each step, and running the workflow. ORBIT also provides visibility into the execution of each node, including its status, output, and errors.

## Key Features

- Create and manage reusable workflows.
- Design workflows using a visual, node-based editor.
- Combine AI agents with conditions and data-transformation steps.
- Validate workflows before execution.
- Run workflows and monitor individual node results.
- Include human approval when a workflow requires manual review.

## Example Workflow

The initial demonstration workflow focuses on customer feedback:

1. Receive customer feedback.
2. Extract relevant information.
3. Classify the feedback.
4. Analyse sentiment and urgency.
5. Check whether human approval is required.
6. Generate a final summary.

## Technology Stack

| Area | Planned Technologies |
|---|---|
| Frontend | React, TypeScript, React Flow, Tailwind CSS |
| Backend | Python, FastAPI |
| Data validation | Pydantic |
| Database access | SQLAlchemy, Alembic |
| Background processing | Celery, Redis |
| Database | MySQL-compatible database |
| Development | Docker Compose, GitHub Actions |

*The technology stack and hosting choices may be adjusted during development.*

## Project Status

| Phase | Status |
|---|---|
| 0. Setup and requirements | ✅ Complete |
| 1. Backend foundation and database | ✅ Complete |
| 2. Frontend and visual editor | Not started |
| 3 to 9 | Not started |

Phase 1 delivers a tested backend: registration, login (JWT), and
create/read/update/delete of your own workflows, persisted in MySQL.
The frontend is still the Vite starter.

## Prerequisites

- Git
- Python 3.12+ (developed on 3.14)
- MySQL 8.0 Community Edition
- Node.js (LTS) and npm

## Local Setup

### 1. Clone

```bash
git clone https://github.com/mee06xhi/orbit.git
cd orbit
```

### 2. Create the databases (once, as MySQL root)

```sql
CREATE DATABASE orbit CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE orbit_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'orbit_user'@'localhost' IDENTIFIED BY 'your-password';
GRANT ALL PRIVILEGES ON orbit.* TO 'orbit_user'@'localhost';
GRANT ALL PRIVILEGES ON orbit_test.* TO 'orbit_user'@'localhost';
FLUSH PRIVILEGES;
```

### 3. Configure

```bash
cp .env.example .env
```

Edit `.env` (repo root): set `DB_PASSWORD` and generate a `SECRET_KEY` with
`python -c "import secrets; print(secrets.token_hex(32))"`.

### 4. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows Git Bash: source .venv/Scripts/activate
                                   # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m alembic upgrade head     # creates the tables
python -m uvicorn app.main:app --reload
```

Run backend commands from `backend/`. Check it works: open
http://127.0.0.1:8000/health, http://127.0.0.1:8000/health/db
(database connected) and http://127.0.0.1:8000/docs for the API docs.

### 5. Tests

```bash
cd backend
python -m pytest -v
```

Tests use the separate `orbit_test` database and refuse to run against any
database whose name does not end in `_test`.

### 6. Frontend (in a second terminal)

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

## API (Phase 1)

| Method and route | Auth | Purpose |
|---|---|---|
| GET /health, /health/db | no | App and database health |
| POST /auth/register | no | Create an account |
| POST /auth/login | no | Returns a JWT (30 minutes) |
| GET /me | yes | Current user |
| GET, POST /workflows | yes | List (paginated) and create your workflows |
| GET, PUT, DELETE /workflows/{id} | yes | Another user's workflow returns 404 |

All errors use one shape: `{"error": {"code": ..., "message": ..., "details": [...]}}`.

## Configuration

Copy `.env.example` to `.env` and fill in values.

- `.env.example` is committed (placeholders only). `.env` is never committed.
- Variables prefixed `VITE_` are bundled into the browser, so never put secrets in them.

## Project Structure

```
backend/    FastAPI app, Alembic migrations, tests
frontend/   React + TypeScript app
infra/      Docker and deployment files (later phases)
docs/       Requirements and architecture diagrams
```

## Documentation

- [Requirements and scope](docs/requirements.md)
- [Architecture diagrams](docs/architecture/overview.md)

## Known Limitations

- Docker is not set up yet (planned before Phase 8).
- CORS has been checked with curl only; it will be confirmed from the real frontend in Phase 2.
- No token refresh (sessions last 30 minutes) and no email verification
  (any well-formed email can register). Both are deliberately out of scope
  for the portfolio demo.
- Fresh-clone verification on Windows used SQLAlchemy 2.0.59, not the pinned
  2.1.10: Windows Application Control blocked 2.1's compiled extension in a
  fresh venv. Verified: setup steps, migration on an empty database, 36 tests.
  Not verified: installing the exact pinned versions. To be verified in CI on
  Linux (Phase 8).

## Future Enhancements

- Workflow templates.
- Parallel execution of workflow steps.
- File and document inputs.
- Workflow version history.
- Additional integrations with external services.
- More detailed execution monitoring and reporting.

## Scope and Limitations

The initial version focuses on controlled workflow execution. It is not intended to be an unrestricted autonomous agent platform. Arbitrary user-provided code execution and large-scale enterprise features are outside the initial scope.
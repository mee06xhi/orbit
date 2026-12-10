# ORBIT — AI Agent Workflow Orchestration Platform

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
| Database access | SQLAlchemy |
| Background processing | Celery, Redis |
| Database | MySQL-compatible database |
| Development | Docker Compose, GitHub Actions |

*The technology stack and hosting choices may be adjusted during development.*

## Prerequisites

- Git
- Python 3.12+ (developed on 3.14)
- Node.js (LTS) and npm

## Local Setup

### 1. Clone

```bash
git clone https://github.com/mee06xhi/orbit.git
cd orbit
```

### 2. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows Git Bash: source .venv/Scripts/activate
                                   # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Check it works: open http://127.0.0.1:8000/health (should show
`{"status":"ok"}`) and http://127.0.0.1:8000/docs for the API docs.

### 3. Frontend (in a second terminal)

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

## Configuration

Copy `.env.example` to `.env` and fill in values.

- `.env.example` is committed (placeholders only). `.env` is never committed.
- Variables prefixed `VITE_` are bundled into the browser, so never put secrets in them.

## Project Structure

```
backend/    FastAPI app and tests
frontend/   React + TypeScript app
infra/      Docker and deployment files (later phases)
docs/       Requirements and architecture diagrams
```

## Documentation

- [Requirements and scope](docs/requirements.md)
- [Architecture diagrams](docs/architecture/overview.md)

## Project Status

**Phase 0 complete (setup).** Phase 1 (backend and database) is next.
The backend exposes a health endpoint and the frontend is the Vite starter;
workflow features are not built yet.


## Future Enhancements

- Workflow templates.
- Parallel execution of workflow steps.
- File and document inputs.
- Workflow version history.
- Additional integrations with external services.
- More detailed execution monitoring and reporting.

## Scope and Limitations

The initial version focuses on controlled workflow execution. It is not intended to be an unrestricted autonomous agent platform. Arbitrary user-provided code execution and large-scale enterprise features are outside the initial scope.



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

## Project Status

ORBIT is currently under development. The initial goal is to build a working platform where users can create, save, validate, execute, and monitor multi-step workflows.

## Project Structure

The repository structure may evolve as development progresses. Project documentation is maintained alongside the source code.

## Future Enhancements

- Workflow templates.
- Parallel execution of workflow steps.
- File and document inputs.
- Workflow version history.
- Additional integrations with external services.
- More detailed execution monitoring and reporting.

## Scope and Limitations

The initial version focuses on controlled workflow execution. It is not intended to be an unrestricted autonomous agent platform. Arbitrary user-provided code execution and large-scale enterprise features are outside the initial scope.



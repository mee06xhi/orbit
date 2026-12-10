# ORBIT — Project Requirements

**Project name:** ORBIT  
**Full name:** AI Agent Workflow Orchestration Platform  
**Document:** Software Requirements Specification (SRS)  
**Version:** 1.0  
**Status:** Initial baseline  
**Last updated:** December 2026

---

## 1. Purpose of This Document

This document defines the functional, non-functional, technical and operational requirements for ORBIT. It establishes what the first working release must provide, what is intentionally excluded, and how completion will be verified.

This document is the reference for implementation and testing. A feature should not be considered complete merely because code has been written; its stated acceptance conditions must also pass.

## 2. Project Overview

ORBIT is a visual platform for designing, executing and monitoring workflows composed of specialised AI agents and deterministic processing steps.

Users will build workflows on a node-based canvas, connect and configure supported nodes, validate the workflow, execute it, and inspect the status, inputs, outputs and errors of individual steps. Workflows can include conditional decisions and human-approval checkpoints.

ORBIT is intended to make multi-step AI-assisted processes reusable, inspectable and controllable. It is not intended to be a general-purpose chatbot or an unrestricted autonomous-agent system.

### 2.1 Problem Statement

Complex tasks often require several stages, such as extracting information, classifying it, applying rules, requesting review and producing a final result. Implementing all of these stages in one long prompt or tightly coupled program can make a process difficult to understand, reuse, debug and control.

AI-generated results may also be inconsistent or incorrectly structured. Without validation and visibility into intermediate steps, it is difficult to identify where a workflow failed or why a particular result was produced.

ORBIT addresses these problems by representing a process as connected, independently configured workflow nodes, with explicit data passing, validation, execution records and human oversight.

### 2.2 Proposed Solution

ORBIT will provide:

- A visual workflow editor for creating and connecting supported nodes.
- A backend workflow engine that validates and executes workflow graphs.
- Specialised AI-agent nodes that perform defined tasks and return structured results.
- Deterministic nodes for transformations and conditional decisions.
- Human-approval checkpoints for workflows that require review.
- Persistent workflow and execution information.
- An execution explorer that displays node-level progress, results and errors.

### 2.3 Guiding Principle

**The workflow engine is the foundation; AI agents are the intelligence that makes it valuable.** The initial implementation must prioritise reliable workflow definition, validation, execution and inspection before adding advanced AI capabilities.

## 3. Project Objectives

1. Allow users to create workflows through a visual, node-based interface.
2. Support workflows that combine AI-powered tasks with ordinary deterministic operations.
3. Validate workflow structure and configuration before execution.
4. Execute valid workflows in dependency order and support conditional branching.
5. Require AI nodes to return structured, validated outputs.
6. Persist workflows, execution records and node-level results.
7. Make execution understandable through status, logs, outputs and error details.
8. Support human approval before a workflow continues past designated checkpoints.
9. Deploy a usable core version publicly using free or free-tier services where feasible.
10. Maintain clear documentation, automated tests and a reproducible local development setup.

## 4. Intended Users and Main Use Case

### 4.1 Intended Users

The initial release is intended for users who want to create and inspect multi-step AI-assisted workflows without implementing the entire process as one custom program.

### 4.2 Initial Demonstration Workflow: Customer-Feedback Intelligence

The first end-to-end demonstration will process a customer-feedback message through a sequence such as:

1. **Input Trigger:** Receive the feedback text.
2. **Extraction Agent:** Extract relevant details such as product, issue and customer request.
3. **Classification Agent:** Assign a supported feedback category.
4. **Sentiment/Urgency Agent:** Estimate sentiment and urgency.
5. **Condition Node:** Evaluate a configured rule, such as whether the feedback is urgent.
6. **Human Approval Node:** Pause the workflow when review is required.
7. **Summary/Output Node:** Produce and display the final structured result.

This is a demonstration template for the platform, not the only workflow ORBIT is intended to support.

## 5. Scope

### 5.1 In Scope — Initial (MVP)

- User registration/login or a clearly documented demo-access approach.
- Create, edit, save, reload and delete workflows.
- Visual node-based workflow editor.
- A defined catalogue of supported node types.
- Node configuration and connection management.
- Workflow graph validation, including rejection of invalid references and cycles.
- Sequential execution of valid workflows.
- Conditional branching using supported conditions.
- Explicit data passing between connected nodes.
- Initial specialised AI-agent types:
  - Information extraction.
  - Classification.
  - Sentiment and urgency analysis.
  - Summarisation.
- Structured AI outputs validated against defined schemas.
- Persisted workflow execution records and node-level results.
- Execution status and error inspection.
- Basic timeout and bounded-retry handling where applicable.
- Human-approval checkpoints with pause and resume behaviour.
- Customer-feedback intelligence as the first complete sample workflow.
- Automated tests, Docker Compose local setup, CI checks and public deployment.

### 5.2 Out of Scope — Initial 

The following must not delay completion of the core release:

- Training a large language model from scratch.
- Unlimited or unrestricted autonomous agents.
- Arbitrary user-provided Python, shell commands or code execution.
- Hundreds of third-party integrations.
- Distributed execution across multiple machines or regions.
- Enterprise billing, subscriptions or complex organisation administration.
- Guaranteed 24/7 availability on free hosting.
- Production processing of sensitive customer data or regulated records.

### 5.3 Future Enhancements

These are possible later additions and are not MVP completion requirements:

- Parallel execution of independent nodes.
- Workflow templates library and richer reusable templates.
- Workflow version history, draft/published versions and rollback.
- File and document inputs, OCR and document intelligence.
- Retrieval-augmented generation and document knowledge bases.
- Natural-language workflow generation, with generated definitions treated as proposals that must be validated and reviewed by the user.
- Real-time execution updates and richer monitoring.
- Execution replay and selective retry.
- Integrations for email, forms, spreadsheets, calendars, issue trackers and messaging platforms.
- Scheduled, webhook, database-event and file-upload triggers.
- Collaboration, shared workflows and role-based access.
- Cost, latency, tracing, alerting and performance metrics.
- Agent evaluation, model comparison, prompt/version tracking and governance.
- Scalable worker infrastructure and enterprise-readiness features.

## 6. User Requirements

| ID | User requirement | Priority |
|---|---|---|
| UR-01 | A user must be able to access ORBIT through a web browser. | Must |
| UR-02 | A user must be able to create and manage workflows. | Must |
| UR-03 | A user must be able to add supported nodes to a visual canvas. | Must |
| UR-04 | A user must be able to connect nodes to define workflow order and data flow. | Must |
| UR-05 | A user must be able to configure supported node settings. | Must |
| UR-06 | A user must be able to validate a workflow before running it. | Must |
| UR-07 | A user must be able to execute a valid workflow. | Must |
| UR-08 | A user must be able to inspect execution progress and individual node results. | Must |
| UR-09 | A user must be able to review and approve or reject a pending approval step. | Must |
| UR-10 | A user should be able to use a sample workflow to understand the platform. | Should |
| UR-11 | A user may later generate a proposed workflow from a natural-language description. | Future |

## 7. Functional Requirements

The system shall satisfy the following requirements. “Must” items define the initial release unless explicitly marked Future.

### 7.1 Access and User Management

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The system shall provide user registration and login, or a clearly documented demo-access mechanism for the initial public demonstration. | Must |
| FR-02 | The system shall restrict access to a user's workflows and execution records according to the selected access model. | Must |
| FR-03 | The system shall provide a way to end an authenticated session when authentication is implemented. | Must |

### 7.2 Workflow Management

| ID | Requirement | Priority |
|---|---|---|
| FR-04 | The system shall allow a user to create a workflow. | Must |
| FR-05 | The system shall allow a user to edit and configure a workflow. | Must |
| FR-06 | The system shall save workflow nodes, connections and configuration persistently. | Must |
| FR-07 | The system shall allow a saved workflow to be reloaded without losing its nodes, connections or configuration. | Must |
| FR-08 | The system shall allow a user to delete a workflow. | Must |
| FR-09 | The system shall provide a supported node catalogue in the workflow editor. | Must |

### 7.3 Visual Workflow Editor

| ID | Requirement | Priority |
|---|---|---|
| FR-10 | The frontend shall provide a node-based visual canvas. | Must |
| FR-11 | A user shall be able to add supported nodes to the canvas. | Must |
| FR-12 | A user shall be able to connect compatible nodes. | Must |
| FR-13 | A user shall be able to select and configure a node. | Must |
| FR-14 | The editor shall display node type and relevant configuration information. | Must |
| FR-15 | The editor shall represent workflow connections clearly enough for users to understand the intended execution path. | Must |

### 7.4 Supported Node Types

The initial node catalogue shall include:

| Node type | Required behaviour | Priority |
|---|---|---|
| Input Trigger | Accept the initial workflow input. | Must |
| AI Agent | Execute a selected supported AI task and return structured output. | Must |
| Condition | Evaluate a configured condition and select the appropriate outgoing path. | Must |
| Transform | Perform a supported deterministic data transformation. | Must |
| Human Approval | Pause execution and wait for an authorised human decision. | Must |
| Output | Present or store the final workflow result. | Must |

The backend shall maintain an explicit allowlist of supported node types. Unknown node types shall be rejected.

### 7.5 Workflow Validation

| ID | Requirement | Priority |
|---|---|---|
| FR-16 | The system shall validate a workflow before execution. | Must |
| FR-17 | The validator shall reject unsupported node types. | Must |
| FR-18 | The validator shall reject invalid or missing node references in connections. | Must |
| FR-19 | The validator shall reject cyclic graphs for the initial directed-acyclic-graph execution model. | Must |
| FR-20 | The validator shall check required node configuration and required inputs. | Must |
| FR-21 | The system shall return understandable validation errors identifying the affected node or connection where possible. | Must |

### 7.6 Workflow Execution Engine

| ID | Requirement | Priority |
|---|---|---|
| FR-22 | The backend shall execute a validated workflow according to its dependency order. | Must |
| FR-23 | The initial execution engine shall support sequential execution. | Must |
| FR-24 | The engine shall pass outputs from completed nodes to their connected downstream nodes according to defined input mappings. | Must |
| FR-25 | The engine shall support conditional branching through Condition nodes. | Must |
| FR-26 | The engine shall record the overall execution status. | Must |
| FR-27 | The engine shall record the status and result of each executed node. | Must |
| FR-28 | The engine shall record safe, useful error information when a node fails. | Must |
| FR-29 | The engine shall support configured timeouts and bounded retries where applicable. | Must |
| FR-30 | The engine shall avoid unbounded retry loops. | Must |
| FR-31 | The engine shall support asynchronous/background execution for workflows that should not block an HTTP request. | Must |
| FR-32 | The engine shall persist sufficient execution state to support inspection and the defined pause/resume behaviour. | Must |
| FR-33 | Independent-node parallel execution may be added in a later release. | Future |

### 7.7 AI Agent Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-34 | The system shall provide an extraction agent for extracting defined information from input text. | Must |
| FR-35 | The system shall provide a classification agent for assigning a supported category. | Must |
| FR-36 | The system shall provide a sentiment/urgency agent for analysing input text. | Must |
| FR-37 | The system shall provide a summarisation agent for producing a concise summary. | Must |
| FR-38 | Each AI agent shall accept a defined input structure. | Must |
| FR-39 | Each AI agent shall return an output matching its defined schema. | Must |
| FR-40 | The backend shall validate AI-agent output before passing it to downstream nodes. | Must |
| FR-41 | The system shall handle malformed or schema-invalid AI output without silently treating it as valid. | Must |
| FR-42 | AI outputs shall be treated as potentially incorrect; the system shall not represent them as guaranteed facts. | Must |
| FR-43 | The AI layer shall use pretrained models or lightweight NLP tools where practical; model adapters should be replaceable. | Must |
| FR-44 | Model selection and evaluation may be expanded with test datasets and model comparisons. | Future |

### 7.8 Human Approval

| ID | Requirement | Priority |
|---|---|---|
| FR-45 | A workflow shall be able to include a Human Approval node. | Must |
| FR-46 | When execution reaches an approval node, the workflow shall pause and record a pending-approval state. | Must |
| FR-47 | The system shall present the information required for the approval decision. | Must |
| FR-48 | An authorised user shall be able to approve or reject the pending step. | Must |
| FR-49 | An approval decision shall be recorded. | Must |
| FR-50 | On approval, the workflow shall resume according to its defined execution path. | Must |
| FR-51 | Rejection shall stop or route the workflow according to the explicitly defined MVP behaviour; the selected behaviour shall be documented and tested. | Must |

### 7.9 Execution Monitoring and Results

| ID | Requirement | Priority |
|---|---|---|
| FR-52 | The frontend shall display the overall execution status. | Must |
| FR-53 | The frontend shall display node-level execution status. | Must |
| FR-54 | A user shall be able to inspect the input and output recorded for an executed node, subject to access controls. | Must |
| FR-55 | A user shall be able to inspect useful error information for a failed node. | Must |
| FR-56 | The system shall retain execution records in persistent storage. | Must |
| FR-57 | The interface should distinguish pending, running, completed, failed and approval-required states where applicable. | Should |
| FR-58 | Advanced tracing, cost/latency dashboards and execution replay may be added later. | Future |

### 7.10 Sample Workflow

| ID | Requirement | Priority |
|---|---|---|
| FR-59 | The system shall include a customer-feedback intelligence workflow as the first complete demonstration. | Must |
| FR-60 | The sample shall demonstrate input, AI processing, conditional branching, approval where applicable, and final output. | Must |
| FR-61 | The repository shall include safe sample inputs for demonstration and testing. | Must |

## 8. Non-Functional Requirements

### 8.1 Usability

- **NFR-01:** The visual editor shall make the workflow structure and connections understandable.
- **NFR-02:** Validation and execution errors shall be presented in clear language.
- **NFR-03:** A first-time user shall be able to load or create the sample workflow and follow its execution.
- **NFR-04:** The interface shall provide clear feedback for saving, validation, execution and approval actions.

### 8.2 Reliability and Error Handling

- **NFR-05:** Invalid workflows shall be rejected before execution begins.
- **NFR-06:** A node failure shall be recorded and shall not be silently reported as successful.
- **NFR-07:** Retry behaviour shall be bounded and configurable where applicable.
- **NFR-08:** Operations that may be retried shall be designed to avoid duplicate side effects where practical, using idempotency controls where needed.
- **NFR-09:** Execution state shall be persisted sufficiently to support inspection and approval pause/resume.
- **NFR-10:** The system shall handle worker restarts and hosting interruptions as safely as the selected infrastructure permits.

### 8.3 Performance and Resource Use

- **NFR-11:** The system shall use lightweight models or local inference options where practical.
- **NFR-12:** Compute-heavy AI tasks shall not unnecessarily block the web request-response cycle.
- **NFR-13:** The application shall document expected limitations such as cold starts, model latency and free-tier resource constraints.
- **NFR-14:** The MVP shall prioritise predictable execution and resource use over high-throughput parallel processing.

### 8.4 Security and Privacy

- **NFR-15:** The backend shall validate workflow definitions and node configurations received from the frontend.
- **NFR-16:** Only allowlisted node types and supported operations shall be executable.
- **NFR-17:** The system shall not execute arbitrary user-supplied Python, shell commands or generated code.
- **NFR-18:** Secrets, credentials and environment-specific configuration shall not be committed to the public repository.
- **NFR-19:** Authentication and authorisation shall protect workflows and execution records when user accounts are enabled.
- **NFR-20:** Errors shown to users shall not expose secrets, credentials or unnecessary internal details.
- **NFR-21:** The initial demonstration shall use synthetic or non-sensitive sample data and shall not claim suitability for regulated or sensitive production records.

### 8.5 Maintainability

- **NFR-22:** Frontend, API, workflow engine, persistence and AI-agent logic shall be separated into understandable modules.
- **NFR-23:** Node handlers and AI adapters shall have clear input and output contracts.
- **NFR-24:** The codebase shall include meaningful automated tests for core validation and execution behaviour.
- **NFR-25:** Setup, configuration, API behaviour and deployment steps shall be documented.

### 8.6 Portability and Availability

- **NFR-26:** The project shall run locally using documented setup instructions and Docker Compose.
- **NFR-27:** The application shall be deployable using the selected hosting providers without hard-coding provider-specific assumptions into core business logic.
- **NFR-28:** The application shall expose a backend health endpoint for deployment checks.
- **NFR-29:** Free-tier availability, quotas, sleep behaviour and service terms shall be treated as constraints; uninterrupted 24/7 availability is not guaranteed.

## 9. Technical Requirements

The following is the planned implementation stack. Specific provider plans and service limits must be checked again when deployment is performed.

| Layer | Planned technology | Purpose |
|---|---|---|
| Frontend | React | Web application UI |
| Frontend language | TypeScript | Typed frontend development |
| Workflow canvas | React Flow (`@xyflow/react`) | Node-based editor and connections |
| Styling | Tailwind CSS | UI styling |
| Backend | Python and FastAPI | REST API and application services |
| Data validation | Pydantic | Request, workflow and AI-output schemas |
| ORM | SQLAlchemy | Database access |
| Database | MySQL-compatible database | Persistent application data |
| Background jobs | Celery | Asynchronous workflow tasks |
| Queue/broker | Redis-compatible service | Background task queue where used |
| AI/NLP | Pretrained/local models and lightweight NLP libraries, such as Hugging Face, spaCy or scikit-learn | Supported AI-agent tasks |
| Local environment | Docker and Docker Compose | Reproducible multi-service development |
| Version control | Git and GitHub | Source control and collaboration |
| CI/CD | GitHub Actions | Automated checks and deployment workflow |
| Frontend hosting | Vercel (planned) | Public frontend deployment |
| Backend hosting | Render (planned) | Public API deployment |
| Hosted database | A MySQL-compatible hosted provider, such as TiDB Cloud Starter (planned) | Persistent deployed data |
| Redis hosting | Upstash or another compatible option, if required and feasible | Hosted queue/broker |

### 9.1 Technology Constraints

- The project should prefer free or free-tier tools and services where feasible.
- No paid API or model service shall be assumed to be permanently free.
- The initial AI implementation should avoid unexpected usage-based costs.
- Hosted database compatibility and migration behaviour shall be tested early.
- Hosting plans, eligibility, quotas and terms must be verified at implementation time.
- The core application should remain understandable and testable locally even if a hosted free-tier service is temporarily unavailable.

## 10. System Requirements

### 10.1 Development Environment

- A computer capable of running a modern code editor, Python, Node.js and Docker.
- A supported Python version compatible with the selected FastAPI and dependency versions.
- A supported Node.js LTS version compatible with the selected frontend tooling.
- Git and access to the project GitHub repository.
- Docker Desktop or an equivalent Docker Engine and Compose setup for local multi-service development.
- Internet access for installing dependencies, accessing hosted services and deployment.

Exact minimum CPU, RAM and disk requirements shall be documented after the selected models and local development environment are tested.

### 10.2 Runtime Environment

- A modern browser with JavaScript enabled.
- A deployed frontend reachable over HTTPS.
- A backend API reachable by the frontend.
- A configured persistent database.
- A queue/broker and worker service when asynchronous execution is enabled.
- Correct environment variables, CORS configuration and service credentials.

## 11. Data and Persistence Requirements

The implementation shall persist, at minimum, the information needed to manage workflows and inspect their executions.

### 11.1 Core Data Concepts

- **User:** Account or demo-access identity, depending on the selected access model.
- **Workflow:** Workflow identity, owner/access association, name and metadata.
- **Workflow definition:** Node definitions, node configuration, connections and canvas-related information needed to reload the workflow.
- **Execution:** A particular run of a workflow, including its overall status and timestamps.
- **Node execution:** Per-node status, input, output, error information and execution timing where available.
- **Approval record:** Pending approval state, decision and relevant decision metadata.

### 11.2 Persistence Behaviour

- Saved workflows shall remain available after the application is restarted, subject to the hosted database service.
- Reloading a workflow shall restore its saved nodes, connections and configuration.
- Execution records shall be associated with the workflow that was run.
- Node-level results and errors shall be persisted for later inspection.
- Pending approval information shall be persisted so the application can identify workflows awaiting a decision after a restart.

The final database schema and migrations shall be documented in the architecture/database documentation.

## 12. API Requirements

The backend shall expose documented API endpoints for the frontend to interact with the platform. The final endpoint paths and request/response schemas shall be maintained in the API documentation.

At a minimum, the API shall support:

- User access/authentication operations, if authentication is enabled.
- Workflow creation, retrieval, update and deletion.
- Workflow validation.
- Workflow execution initiation.
- Execution status and detail retrieval.
- Node-level execution detail retrieval.
- Approval decision submission.
- A health-check endpoint.

API requests and responses shall use defined schemas. The backend shall validate incoming data and return useful error responses for invalid requests.

## 13. AI and Output-Quality Requirements

- AI agents shall perform narrowly defined tasks rather than acting as unrestricted general-purpose agents.
- Each agent shall have documented input and output schemas.
- Structured outputs shall be validated before downstream use.
- Invalid, incomplete or unparseable model responses shall be handled explicitly.
- Where a confidence score or threshold is used, its meaning and limitations shall be documented.
- Human review shall be used for decisions that the workflow design marks as requiring approval.
- The project shall include representative test inputs and expected output properties for the initial agents.
- AI quality shall be evaluated separately from workflow-engine correctness. A workflow executing successfully does not prove that an AI prediction is factually correct.

## 14. Testing and Quality Requirements

The project shall include the following testing levels:

| Test type | Required coverage |
|---|---|
| Unit tests | Node handlers, condition evaluation, transformations, validators and AI adapters |
| Graph tests | Valid DAGs, cycles, missing references, unsupported nodes and branch behaviour |
| API tests | Workflow CRUD, validation, execution, status retrieval and approvals |
| Integration tests | Database, queue, worker and execution-engine interactions |
| AI evaluation | Schema compliance and task quality on representative test data |
| Failure tests | Invalid model output, node exceptions, timeouts, retry limits and worker interruptions |
| End-to-end tests | Create or load a workflow, execute it, inspect results and complete an approval step |
| Deployment smoke tests | Frontend-to-backend communication, health endpoint and persistence on the deployed environment |

A pull request should not be merged if essential backend tests, frontend checks or build validation fail. The deployed application shall have a documented smoke-test procedure.

## 15. Deployment Requirements

### 15.1 Deployment Objective

The primary delivery goal is a publicly accessible application that demonstrates the complete core workflow journey. A local-only application does not satisfy the final deployment objective.

### 15.2 Planned Deployment Arrangement

- Frontend: Vercel.
- Backend API: Render.
- Persistent database: a hosted MySQL-compatible provider, such as TiDB Cloud Starter.
- Redis: Upstash or another compatible provider where required and feasible.
- CI/CD: GitHub Actions.
- Local multi-service setup: Docker Compose.

These are planned options, not guarantees of permanent free availability. Their free-tier eligibility, usage limits, terms and technical compatibility must be verified before committing to them.

### 15.3 Deployment Checks

- Frontend and backend URLs shall be documented.
- The frontend shall communicate with the deployed API.
- CORS shall be configured for the deployed frontend origin.
- Secrets shall be configured through environment variables or the provider's secret-management facility.
- Database migrations shall run successfully against the hosted database.
- The backend health endpoint shall respond successfully.
- A sample workflow shall be executable on the deployed application.
- The team shall document known free-tier limitations, including cold starts or service sleep behaviour.

## 16. Constraints, Assumptions and Risks

### 16.1 Constraints

- Development and deployment should use free or free-tier services wherever practical.
- Compute resources may limit the size and speed of locally hosted models.
- Hosted free services may sleep, restart, impose quotas or change their terms.
- A hosted MySQL-compatible database may differ from the local database in supported features.
- The MVP must remain small enough to complete and deploy before advanced features are attempted.

### 16.2 Assumptions

- Users will initially work with the node types and operations explicitly supported by ORBIT.
- The first demonstration will use customer-feedback text and non-sensitive sample data.
- AI models may produce incorrect or malformed responses; validation and review are therefore required.
- The first execution model will be a validated directed acyclic graph with sequential execution and supported conditional branching.

### 16.3 Key Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Scope becomes too large | Complete the core end-to-end workflow before advanced features. |
| Local model exceeds available hardware resources | Start with lightweight models and keep model adapters replaceable. |
| Free hosting sleeps or restarts | Persist state, use bounded tasks, test restart behaviour and document cold starts. |
| Hosted database differs from local MySQL | Test migrations and compatibility early. |
| Free-tier quotas or terms change | Avoid provider lock-in and document alternatives. |
| AI output is invalid or inconsistent | Use schemas, parsing, validation, thresholds and human review. |
| Retries create duplicate side effects | Use idempotency controls and make operations safe to repeat. |
| Workflow graph execution is incorrect | Begin with DAG validation and sequential execution; defer parallelism. |
| Generated workflow definitions are unsafe | Allowlist node types, validate configuration and never execute generated code. |
| Deployment configuration is incorrect | Use environment-specific settings, health checks, CORS tests and smoke tests. |

## 17. Acceptance Criteria — Definition of Done

The initial release shall be considered complete only when the following criteria have been demonstrated:

- [ ] A user can access the public application through its documented URL.
- [ ] A new user can register or use the documented demo-access method.
- [ ] A user can create a workflow and add supported nodes.
- [ ] A user can connect nodes and configure them.
- [ ] A user can save a workflow and reload it without losing nodes, connections or configuration.
- [ ] The backend rejects unsupported node types.
- [ ] The backend rejects invalid references and cyclic graphs before execution.
- [ ] A valid workflow can be executed.
- [ ] The execution produces a persistent execution record.
- [ ] At least one AI node produces a structured output that passes schema validation.
- [ ] The customer-feedback demonstration includes the intended multi-step processing path.
- [ ] Conditional branching selects the expected path for known test inputs.
- [ ] A workflow can pause at a human-approval checkpoint and resume after an authorised decision.
- [ ] A user can inspect overall execution status and node-level results.
- [ ] A failed node records a useful error rather than appearing successful.
- [ ] The backend health endpoint works on the deployed service.
- [ ] The local project can be started using the documented setup, including Docker Compose where configured.
- [ ] Essential automated tests and frontend build checks pass.
- [ ] The repository contains setup, architecture, API and deployment documentation.
- [ ] The public demo uses safe sample data and documents known hosting limitations.

## 18. Project Deliverables

The completed project is expected to include:

1. Public frontend URL.
2. Public backend API URL and health endpoint.
3. Working hosted persistent database for the deployed demonstration.
4. GitHub repository with source code and meaningful commit history.
5. Local Docker Compose environment.
6. Visual workflow editor with supported node catalogue.
7. Workflow validation and execution engine with conditional branching.
8. Specialised AI-agent implementations and documented evaluation.
9. Execution monitoring and human-approval functionality.
10. Automated tests and GitHub Actions workflow.
11. README, architecture diagram, database design, setup guide and deployment notes.
12. Sample workflow templates and safe sample inputs.
13. Short demonstration recording or screenshots.

## 19. Requirement Management

- Requirements shall be treated as the baseline for the MVP.
- New ideas shall first be classified as **Must**, **Should**, **Could** or **Future**.
- A future-scope feature shall not be added to the MVP merely because it is technically interesting.
- Any change that affects architecture, data models, APIs or acceptance criteria shall be reflected in this document and the relevant technical documentation.
- A requirement shall be marked complete only after its acceptance condition has been tested.
- Progress reviews should record completed work, evidence, blockers, the next small action and any scope changes.

## 20. Related Project Documentation

| File | Purpose |
|---|---|
| `README.md` | Public project introduction, features, screenshots, setup and usage |
| `requirements.md` | This document: project and software requirements |
| `requirements.txt` | Python package dependencies; not the project requirements specification |
| `docs/architecture.md` | System components, interactions and architecture diagram |
| `docs/database_design.md` | Database entities, relationships and schema decisions |
| `docs/api.md` | API endpoints, request/response schemas and error formats |
| `docs/development_plan.md` | Development phases, tasks, status and milestones |
| `docs/deployment.md` | Environment variables, hosting setup, deployment and smoke tests |

---

**End of document**
"""

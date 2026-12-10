# ORBIT Architecture

```mermaid
flowchart LR
    U[User / Browser] --> F[React + React Flow<br/>Frontend]
    F -->|HTTPS REST| A[FastAPI API]
    A --> DB[(MySQL-compatible DB)]
    A -->|enqueue run| Q[(Redis queue)]
    Q --> W[Celery Worker]
    W --> E[Workflow Engine]
    E --> AG[AI Agent Registry]
    E --> DB
```

# Primary user flow

```mermaid
flowchart TD
    A[Register / Login] --> B[Create or load workflow]
    B --> C[Add and connect nodes]
    C --> D[Save + Validate]
    D --> E[Execute]
    E --> F{Needs approval?}
    F -- Yes --> G[Approval Centre]
    G --> H[Approve / Reject]
    H --> I[Execution completes]
    F -- No --> I
    I --> J[Inspect execution trace]
```
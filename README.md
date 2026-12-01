# ATLAS

### Cloud Intelligence & Reliability Platform

**A backend control plane for deployment orchestration, environment governance, and application reliability.**

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)" alt="FastAPI"/>   \<img src="[https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge\&logo=postgresql\&logoColor=white)" alt="PostgreSQL"/>   \<img src="[https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge)" alt="SQLAlchemy"/>   \<img src="[https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge\&logo=pytest\&logoColor=white)" alt="Pytest"/> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Automated_Tests-33_Passing-success?style=flat-square](https://img.shields.io/badge/Automated_Tests-33_Passing-success?style=flat-square)" alt="33 passing tests"/>   \<img src="[https://img.shields.io/badge/Statement_Coverage-100%25-success?style=flat-square](https://img.shields.io/badge/Statement_Coverage-100%25-success?style=flat-square)" alt="100% statement coverage"/>   \<img src="[https://img.shields.io/badge/Code_Quality-Ruff-261230?style=flat-square&logo=ruff](https://img.shields.io/badge/Code_Quality-Ruff-261230?style=flat-square\&logo=ruff)" alt="Ruff"/>   \<img src="[https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=flat-square\&logo=github-actions\&logoColor=white)" alt="GitHub Actions"/> \</p>

---

## 01 — The Vision

Modern engineering teams need more than a way to deploy applications. They need a consistent control layer for managing deployment requests, validating configurations, governing production changes, and tracking operational state.

**ATLAS explores that control-plane architecture.**

It provides a REST-based backend through which application deployment requests can be submitted, persisted, approved when required, and advanced through a controlled lifecycle.

The project focuses on backend engineering fundamentals that matter in real platform teams:

- API design and request validation
- Persistent state management
- Environment-aware deployment workflows
- Production approval gates
- Database transaction handling
- Error handling and lifecycle consistency
- Automated testing and continuous integration

> **Engineering principle:** A deployment workflow should be explicit, traceable, validated, and predictable.

## 02 — Platform at a Glance

| Dimension         | Implementation                                    |
| ----------------- | ------------------------------------------------- |
| Project           | ATLAS — Cloud Intelligence & Reliability Platform |
| Architecture      | Backend control-plane service                     |
| API framework     | FastAPI                                           |
| Language          | Python 3.12                                       |
| Database          | PostgreSQL                                        |
| ORM               | SQLAlchemy                                        |
| Schema migrations | Alembic                                           |
| Data validation   | Pydantic                                          |
| Testing           | Pytest + FastAPI TestClient                       |
| Code quality      | Ruff                                              |
| CI                | GitHub Actions                                    |
| API documentation | OpenAPI / Swagger UI                              |

### Core capabilities

| Capability             | What it does                                                        |
| ---------------------- | ------------------------------------------------------------------- |
| Deployment intake      | Accepts and validates deployment requests                           |
| Environment governance | Applies different workflows to development, staging, and production |
| Production approval    | Holds production requests for explicit approval                     |
| Lifecycle management   | Tracks deployment state transitions                                 |
| Persistent storage     | Stores deployment records in PostgreSQL                             |
| Health monitoring      | Exposes liveness and readiness endpoints                            |
| Automated verification | Tests API behavior, error paths, and database handling              |

## 03 — System Architecture

ATLAS follows a layered backend architecture that separates HTTP request handling, validation, persistence, and database operations.

```mermaid
flowchart TB
    U["Client / Developer"]
    API["FastAPI Control Plane"]
    VAL["Pydantic Validation"]
    SVC["Deployment Workflow"]
    DBL["SQLAlchemy Data Layer"]
    PG[("PostgreSQL")]
    MIG["Alembic Migrations"]

    U --> API
    API --> VAL
    VAL --> SVC
    SVC --> DBL
    DBL --> PG
    MIG --> PG

    style U fill:#172554,color:#fff,stroke:#3b82f6
    style API fill:#0f766e,color:#fff,stroke:#14b8a6
    style VAL fill:#1e3a8a,color:#fff,stroke:#60a5fa
    style SVC fill:#312e81,color:#fff,stroke:#818cf8
    style DBL fill:#7c2d12,color:#fff,stroke:#fb923c
    style PG fill:#164e63,color:#fff,stroke:#22d3ee
    style MIG fill:#3f3f46,color:#fff,stroke:#a1a1aa
```

### Request processing pipeline

1. A client submits a deployment request.
2. FastAPI receives the HTTP request.
3. Pydantic validates the request fields and constraints.
4. The workflow determines the appropriate deployment state.
5. SQLAlchemy persists the deployment record.
6. The API returns a structured response.
7. Subsequent operations advance the lifecycle.

## 04 — Deployment Lifecycle

The central workflow is a state-driven deployment process.

```mermaid
flowchart TD
    A(["Deployment Request"]) --> B["Validate Request"]
    B --> C{"Environment?"}

    C -->|"Development / Staging"| D["Accepted"]
    C -->|"Production"| E["Awaiting Approval"]

    E --> F{"Approval Granted?"}
    F -->|"No"| G["Remains Awaiting Approval"]
    F -->|"Yes"| H["Approved"]

    D --> I["Start Deployment"]
    H --> I
    I --> J["Provisioning"]

    J --> K{"Completion Outcome"}
    K -->|"Success"| L(["Deployed"])
    K -->|"Failure"| M(["Failed"])

    style A fill:#1e3a8a,color:#fff
    style E fill:#92400e,color:#fff
    style H fill:#065f46,color:#fff
    style J fill:#3730a3,color:#fff
    style L fill:#166534,color:#fff
    style M fill:#991b1b,color:#fff
```

### Lifecycle states

| State               | Meaning                                      |
| ------------------- | -------------------------------------------- |
| `accepted`          | A non-production request has been accepted   |
| `awaiting_approval` | A production request is waiting for approval |
| `approved`          | Production approval has been granted         |
| `provisioning`      | The deployment workflow has started          |
| `deployed`          | The workflow has completed successfully      |
| `failed`            | The workflow has completed unsuccessfully    |

### Workflow rules

- Development and staging requests enter the `accepted` state.
- Production requests enter `awaiting_approval`.
- Production requests must be approved before they can start.
- Only eligible requests can enter `provisioning`.
- A provisioning request can finish as `deployed` or `failed`.
- Invalid operations are rejected rather than silently changing state.

## 05 — REST API Reference

Base URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

| Method | Endpoint                                    | Purpose                          |
| ------ | ------------------------------------------- | -------------------------------- |
| `GET`  | `/`                                         | Service information              |
| `GET`  | `/health/live`                              | Liveness check                   |
| `GET`  | `/health/ready`                             | Database readiness check         |
| `GET`  | `/api/v1/catalog`                           | Available deployment catalog     |
| `POST` | `/api/v1/deployments`                       | Create a deployment request      |
| `GET`  | `/api/v1/deployments/{request_id}`          | Retrieve a deployment            |
| `POST` | `/api/v1/deployments/{request_id}/approve`  | Approve a production request     |
| `POST` | `/api/v1/deployments/{request_id}/start`    | Start the deployment workflow    |
| `POST` | `/api/v1/deployments/{request_id}/complete` | Complete with success or failure |

### Example: Create a deployment

**Request**

```http
POST /api/v1/deployments
Content-Type: application/json
```

```json
{
  "application": "payments-api",
  "runtime": "python",
  "environment": "development",
  "replicas": 2,
  "cpu_request": "100m",
  "memory_request": "128Mi",
  "owner_email": "engineer@example.com"
}
```

**Supported validation rules**

| Field            | Constraint                                        |
| ---------------- | ------------------------------------------------- |
| `application`    | Lowercase application identifier; 3–31 characters |
| `runtime`        | `python`, `java`, or `go`                         |
| `environment`    | `development`, `staging`, or `production`         |
| `replicas`       | Between 1 and 10                                  |
| `owner_email`    | Between 5 and 254 characters                      |
| `cpu_request`    | String resource request                           |
| `memory_request` | String resource request                           |

### Example: Production approval

A production request initially enters `awaiting_approval`.

```http
POST /api/v1/deployments/{request_id}/approve
```

After approval, the request transitions to `approved` and can enter the deployment workflow.

### Example: Complete a deployment

```http
POST /api/v1/deployments/{request_id}/complete
Content-Type: application/json
```

```json
{
  "outcome": "deployed"
}
```

The completion outcome supports `deployed` or `failed`, subject to the lifecycle rules.

## 06 — Database Design

ATLAS uses PostgreSQL as its persistent data store, SQLAlchemy for database access, and Alembic for schema versioning.

### Deployment request entity

```mermaid
erDiagram
    DEPLOYMENT_REQUESTS {
        UUID id PK
        VARCHAR application
        VARCHAR runtime
        VARCHAR environment
        INTEGER replicas
        VARCHAR cpu_request
        VARCHAR memory_request
        VARCHAR owner_email
        VARCHAR status
        TIMESTAMP created_at
    }
```

### Persistence considerations

- UUID-based deployment identifiers.
- Explicit deployment status.
- Timestamped records.
- Database-backed request retrieval.
- Status index for status-oriented lookups.
- Version-controlled schema migrations.
- Transaction rollback handling for failed operations.

## 07 — Reliability & Error Handling

A backend workflow must handle unsuccessful operations as carefully as successful ones.

ATLAS includes handling and tests for:

- Invalid deployment identifiers.
- Missing deployment records.
- Invalid lifecycle transitions.
- Duplicate production approval attempts.
- Database connection readiness.
- Database commit failures.
- Transaction rollback behavior.
- Cleanup of database sessions.

The goal is to make workflow behavior deterministic and prevent failed database operations from being treated as successful state changes.

## 08 — Testing & Code Quality

Testing is an important part of the engineering design, not an afterthought.

### Current verification results

| Metric              | Result |
| ------------------- | -----: |
| Automated tests     |     33 |
| Passing tests       |     33 |
| Failed tests        |      0 |
| Statement coverage  |   100% |
| Statements measured |    175 |
| Ruff lint checks    | Passed |

```mermaid
flowchart LR
    A["Code Change"] --> B["Git Push"]
    B --> C["GitHub Actions"]
    C --> D["Install Dependencies"]
    D --> E["Run Pytest"]
    E --> F["Run Ruff"]
    F --> G["CI Result"]

    style A fill:#1e3a8a,color:#fff
    style C fill:#1d4ed8,color:#fff
    style E fill:#065f46,color:#fff
    style F fill:#7c2d12,color:#fff
    style G fill:#164e63,color:#fff
```

### Test strategy

| Test area       | Focus                                        |
| --------------- | -------------------------------------------- |
| API tests       | Endpoint behavior and HTTP responses         |
| Database tests  | Database configuration and connection checks |
| Error handling  | Commit failures, rollback, and cleanup       |
| Lifecycle tests | Approval, start, and completion transitions  |
| Coverage        | Statement-level execution coverage           |

**Coverage note:** 100% statement coverage means every measured statement was executed by the current test suite. It does not prove that every possible branch, input, or production failure has been tested.

## 09 — Repository Structure

```text
ATLAS-Cloud-Intelligence-Platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── alembic/
│   ├── versions/
│   │   ├── 509c1b9230f6_create_deployment_requests_table.py
│   │   └── 8174457140a2_index_deployment_status.py
│   └── env.py
│
├── services/
│   └── control-plane/
│       └── src/
│           └── atlas_api/
│               ├── __init__.py
│               ├── database.py
│               ├── main.py
│               └── models.py
│
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_database.py
│   └── test_error_handling.py
│
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
└── README.md
```

## 10 — Run ATLAS Locally

### Prerequisites

- Python 3.11 or newer
- PostgreSQL
- Git
- PowerShell, Terminal, or another command-line environment

### Step 1: Clone the repository

```bash
git clone https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform.git
cd ATLAS-Cloud-Intelligence-Platform
```

### Step 2: Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Step 4: Configure the database

Create a PostgreSQL database and configure your local `.env` file using `.env.example` as a reference.

Example format:

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:PORT/DATABASE
```

Use your own local database credentials. Never commit `.env` or real credentials to GitHub.

### Step 5: Apply database migrations

```bash
alembic upgrade head
```

### Step 6: Start the API

```bash
uvicorn atlas_api.main:app --reload --app-dir services/control-plane/src
```

### Step 7: Open the API documentation

```text
http://127.0.0.1:8000/docs
```

### Step 8: Run tests

```bash
python -m pytest -q
```

### Step 9: Check statement coverage

```bash
python -m pytest --cov=atlas_api --cov-report=term-missing
```

### Step 10: Run code quality checks

```bash
ruff check .
```

## 11 — Engineering Decisions

| Decision                  | Reason                                                     |
| ------------------------- | ---------------------------------------------------------- |
| FastAPI                   | Typed request handling and automatic OpenAPI documentation |
| Pydantic                  | Declarative input validation                               |
| PostgreSQL                | Relational persistence and transactional operations        |
| SQLAlchemy                | Structured database access and ORM mapping                 |
| Alembic                   | Reproducible schema evolution                              |
| UUID identifiers          | Non-sequential resource identifiers                        |
| Explicit lifecycle states | Controlled workflow transitions                            |
| Pytest                    | Repeatable automated verification                          |
| SQLite test database      | Isolated tests without requiring a live PostgreSQL service |
| GitHub Actions            | Automated checks on repository changes                     |

## 12 — Current Scope & Engineering Roadmap

ATLAS is currently a **backend control-plane prototype**. Its lifecycle operations simulate deployment orchestration and do not provision actual cloud resources or Kubernetes workloads.

### Implemented

- [x] FastAPI control-plane service
- [x] Deployment request validation
- [x] PostgreSQL persistence
- [x] SQLAlchemy data models
- [x] Alembic migrations
- [x] Production approval workflow
- [x] Deployment lifecycle endpoints
- [x] Health and readiness endpoints
- [x] Database error handling and rollback
- [x] Automated API and database tests
- [x] 100% statement coverage in the current suite
- [x] Ruff lint checks
- [x] GitHub Actions CI workflow

### Planned engineering extensions

- [ ] Authentication and role-based authorization
- [ ] Secure production approval permissions
- [ ] Real Kubernetes integration
- [ ] Cloud-provider provisioning adapters
- [ ] Background task processing
- [ ] Retry policies and idempotency
- [ ] Structured logs and correlation IDs
- [ ] Metrics, tracing, and observability
- [ ] Deployment history and audit events
- [ ] Rate limiting and API security controls
- [ ] Integration and load testing

## 13 — Engineering Philosophy

ATLAS is built around five principles:

**01 — Explicit State**

Every workflow should have a defined state and permitted transitions.

**02 — Data Integrity**

Persistence and transaction handling should protect the consistency of application state.

**03 — Environment Awareness**

Production workflows should not automatically follow the same path as development workflows.

**04 — Testability**

Critical behavior should be verifiable through automated, repeatable tests.

**05 — Incremental Architecture**

A reliable control plane should evolve through clear interfaces and independently testable components.

## 14 — About the Project

**ATLAS — Cloud Intelligence & Reliability Platform** is an independent backend engineering project focused on cloud-platform concepts, deployment lifecycle management, API architecture, relational persistence, and automated software verification.

**Repository:** [ATLAS on GitHub](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform)

**Author:** Akanksha Deshmukh

---

\<p align="center">
&#x20; \<strong>ATLAS\</strong>\<br/>
&#x20; \<em>Engineering control. Operational clarity. Reliable systems.\</em>
\</p>

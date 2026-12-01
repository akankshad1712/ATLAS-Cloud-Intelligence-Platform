
<div align="center">

# ✦ ATLAS

### CLOUD INTELLIGENCE & RELIABILITY PLATFORM

**A backend control plane for deployment orchestration, environment governance, and application reliability.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge)](https://www.sqlalchemy.org/)
[![Pytest](https://img.shields.io/badge/Pytest-Tested-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://pytest.org/)

[![Tests](https://img.shields.io/badge/Tests-33_Passing-success?style=flat-square)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform)
[![Coverage](https://img.shields.io/badge/Statement_Coverage-100%25-success?style=flat-square)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform)
[![Code Quality](https://img.shields.io/badge/Code_Quality-Ruff- D7FF64?style=flat-square)](https://docs.astral.sh/ruff/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

<br/>

**DESIGN · ORCHESTRATE · GOVERN · OBSERVE**

[Explore the Project](#-project-overview) ·
[Architecture](#-system-architecture) ·
[Quick Start](#-quick-start) ·
[API Reference](#-api-reference)

</div>

---

## 01 — Project Overview

ATLAS is a backend-focused cloud platform engineering project designed around a central control-plane concept.

It provides APIs to register deployment requests, validate deployment configurations, manage production approval workflows, and track deployment lifecycle transitions.

Instead of allowing deployment requests to move directly into execution, ATLAS introduces a structured workflow that separates request submission, approval, provisioning, and completion.

### The engineering problem

Application deployment workflows need more than an endpoint that accepts a request.

They need:

- Structured request validation.
- Environment-aware deployment policies.
- Explicit production approval.
- Persistent deployment records.
- Controlled lifecycle transitions.
- Consistent error handling.
- Automated verification through tests.

### The ATLAS approach

| Engineering concern | ATLAS implementation |
|---|---|
| API layer | FastAPI REST endpoints |
| Request validation | Pydantic schemas |
| Persistence | PostgreSQL |
| ORM | SQLAlchemy |
| Schema evolution | Alembic migrations |
| Production governance | Approval workflow |
| Lifecycle management | Explicit status transitions |
| Automated testing | Pytest and FastAPI TestClient |
| Code quality | Ruff |
| Continuous integration | GitHub Actions workflow |

---

## 02 — System Architecture

ATLAS follows a layered backend architecture.

```mermaid
flowchart TB
    CLIENT["Client / API Consumer"]
    API["FastAPI Control Plane"]
    VALIDATION["Pydantic Validation"]
    POLICY["Environment & Approval Rules"]
    SERVICE["Deployment Lifecycle"]
    ORM["SQLAlchemy ORM"]
    DB[("PostgreSQL Database")]

    CLIENT --> API
    API --> VALIDATION
    VALIDATION --> POLICY
    POLICY --> SERVICE
    SERVICE --> ORM
    ORM --> DB

    DB -. "Persisted deployment state" .-> ORM
    ORM -. "Database result" .-> SERVICE
    SERVICE -. "API response" .-> CLIENT

    classDef client fill:#172554,stroke:#60A5FA,color:#FFFFFF
    classDef api fill:#134E4A,stroke:#2DD4BF,color:#FFFFFF
    classDef logic fill:#312E81,stroke:#A5B4FC,color:#FFFFFF
    classDef data fill:#3F1D2E,stroke:#F472B6,color:#FFFFFF

    class CLIENT client
    class API,VALIDATION api
    class POLICY,SERVICE,ORM logic
    class DB data
```

### Request processing pipeline

```mermaid
flowchart TD
    A["Deployment Request"] --> B["Validate Input"]
    B --> C{"Valid Request?"}
    C -->|No| D["Return Validation Error"]
    C -->|Yes| E{"Environment"}
    E -->|Production| F["Awaiting Approval"]
    E -->|Development / Staging| G["Accepted"]
    F --> H["Approval Endpoint"]
    H --> I["Approved"]
    G --> J["Start Deployment"]
    I --> J
    J --> K["Provisioning"]
    K --> L{"Deployment Outcome"}
    L -->|Success| M["Deployed"]
    L -->|Failure| N["Failed"]

    classDef input fill:#172554,stroke:#60A5FA,color:#FFFFFF
    classDef process fill:#134E4A,stroke:#2DD4BF,color:#FFFFFF
    classDef decision fill:#422006,stroke:#FBBF24,color:#FFFFFF
    classDef result fill:#312E81,stroke:#A5B4FC,color:#FFFFFF

    class A input
    class B,F,G,H,I,J,K process
    class C,E,L decision
    class D,M,N result
```

> **Implementation note:** The current project implements and tests the control-plane workflow and its database persistence. Provisioning is simulated; it does not currently create real cloud infrastructure or Kubernetes workloads.

---

## 03 — Deployment Lifecycle & Governance

ATLAS uses explicit states to make deployment progression understandable and testable.

| Status | Meaning |
|---|---|
| `awaiting_approval` | Production request is waiting for approval |
| `accepted` | Non-production request has been accepted |
| `approved` | Production request has been approved |
| `provisioning` | Deployment lifecycle has started |
| `deployed` | Deployment simulation completed successfully |
| `failed` | Deployment simulation completed unsuccessfully |

### Lifecycle state machine

```mermaid
stateDiagram-v2
    [*] --> awaiting_approval: Production request
    [*] --> accepted: Development / Staging request

    awaiting_approval --> approved: Approve
    approved --> provisioning: Start

    accepted --> provisioning: Start

    provisioning --> deployed: Complete successfully
    provisioning --> failed: Complete with failure

    deployed --> [*]
    failed --> [*]
```

### Governance principles

- Production requests require an explicit approval step.
- Invalid lifecycle transitions are rejected.
- Repeated approval attempts are rejected.
- Deployment records are persisted in the database.
- API errors use appropriate HTTP status codes.

**Security boundary:** The current approval endpoint is a demonstration workflow and does not yet implement authentication or role-based authorization. It should not be exposed as a production approval system without those controls.

---

## 04 — Technology Stack

| Layer | Technologies | Purpose |
|---|---|---|
| Language | Python 3.12 | Backend implementation |
| API framework | FastAPI | REST API development |
| Validation | Pydantic | Input and response schemas |
| Database | PostgreSQL | Persistent data storage |
| ORM | SQLAlchemy | Database operations |
| Migrations | Alembic | Version-controlled schema changes |
| Database driver | Psycopg 3 | PostgreSQL connectivity |
| Testing | Pytest | Automated test execution |
| API testing | FastAPI TestClient / HTTPX | Endpoint verification |
| Coverage | pytest-cov | Statement coverage measurement |
| Linting | Ruff | Import organization and code quality |
| CI | GitHub Actions | Automated checks |

---

## 05 — Project Structure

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
├── docs/
│
├── infra/
│
├── observability/
│
├── platform/
│
├── security/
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
├── check_db.py
├── Dockerfile
├── LICENSE
├── Makefile
├── pyproject.toml
└── README.md
```

---

## 06 — API Reference

Base URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Core endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | API root |
| `GET` | `/health/live` | Liveness check |
| `GET` | `/health/ready` | Database readiness check |
| `GET` | `/api/v1/catalog` | Deployment catalog |
| `POST` | `/api/v1/deployments` | Submit deployment request |
| `GET` | `/api/v1/deployments/{request_id}` | Retrieve deployment |
| `POST` | `/api/v1/deployments/{request_id}/approve` | Approve production request |
| `POST` | `/api/v1/deployments/{request_id}/start` | Start lifecycle |
| `POST` | `/api/v1/deployments/{request_id}/complete` | Complete lifecycle |

### Example — Create a deployment request

**Request**

```http
POST /api/v1/deployments
Content-Type: application/json
```

```json
{
  "application": "payment-service",
  "runtime": "python",
  "environment": "development",
  "replicas": 2,
  "cpu_request": "100m",
  "memory_request": "128Mi",
  "owner_email": "developer@example.com"
}
```

**Supported runtimes**

- Python
- Java
- Go

**Supported environments**

- Development
- Staging
- Production

**Validation rules**

| Field | Rule |
|---|---|
| `application` | Lowercase application identifier; 3–31 characters |
| `runtime` | `python`, `java`, or `go` |
| `environment` | `development`, `staging`, or `production` |
| `replicas` | Integer between 1 and 10 |
| `owner_email` | 5–254 characters |

### Example — Production approval

```http
POST /api/v1/deployments/{request_id}/approve
```

Production requests initially enter `awaiting_approval`. A successful approval changes the status to `approved`.

### Example — Start lifecycle

```http
POST /api/v1/deployments/{request_id}/start
```

Accepted or approved requests transition to `provisioning`.

### Example — Complete lifecycle

```http
POST /api/v1/deployments/{request_id}/complete
Content-Type: application/json
```

```json
{
  "status": "deployed"
}
```

A completed lifecycle transitions to either `deployed` or `failed`.

---

## 07 — Database Design

ATLAS uses PostgreSQL for persistent deployment request management.

### Deployment request entity

| Column | Purpose |
|---|---|
| `id` | Unique UUID |
| `application` | Application identifier |
| `runtime` | Application runtime |
| `environment` | Target environment |
| `replicas` | Requested replica count |
| `cpu_request` | CPU resource request |
| `memory_request` | Memory resource request |
| `owner_email` | Request owner |
| `status` | Current lifecycle state |
| `created_at` | Request creation timestamp |

### Database engineering

- SQLAlchemy declarative models.
- PostgreSQL-backed persistence.
- Alembic schema migrations.
- Status index for deployment-state queries.
- SQLAlchemy sessions for database operations.
- Database connection verification.
- Transaction commit and rollback handling.

### Migration commands

```powershell
alembic upgrade head
```

To inspect the current migration:

```powershell
alembic current
```

---

## 08 — Testing & Code Quality

Testing is a core part of the ATLAS engineering workflow.

<details>
<summary><strong>Automated test results — 33 tests</strong></summary>

| Test module | Tests | Coverage area |
|---|---:|---|
| `test_api.py` | 25 | API endpoints and lifecycle |
| `test_database.py` | 2 | Database configuration and connection |
| `test_error_handling.py` | 6 | Error handling and transaction behavior |
| **Total** | **33** | **Backend test suite** |

Latest local test result:

```text
33 passed, 1 warning

TOTAL
175 statements
0 missed
100% statement coverage
```

The coverage result is statement coverage for the measured `atlas_api` package, not branch coverage.

</details>

### Test architecture

```mermaid
flowchart TD
    A["Pytest Test Suite"] --> B["FastAPI TestClient"]
    A --> C["Database Tests"]
    A --> D["Error Handling Tests"]

    B --> E["API & Lifecycle Assertions"]
    C --> F["Connection Verification"]
    D --> G["Commit / Rollback Verification"]

    E --> H["Test Results"]
    F --> H
    G --> H

    H --> I["Coverage Report"]
```

### Run tests

```powershell
python -m pytest -q
```

### Generate coverage report

```powershell
python -m pytest --cov=atlas_api --cov-report=term-missing
```

### Run code-quality checks

```powershell
ruff check .
```

---

## 09 — Continuous Integration

ATLAS includes a GitHub Actions workflow to automate backend verification.

```mermaid
flowchart LR
    A["Git Push / Pull Request"] --> B["GitHub Actions"]
    B --> C["Set Up Python"]
    C --> D["Install Dependencies"]
    D --> E["Run Pytest"]
    E --> F["Run Ruff"]
    F --> G["CI Result"]

    classDef trigger fill:#172554,stroke:#60A5FA,color:#FFFFFF
    classDef process fill:#134E4A,stroke:#2DD4BF,color:#FFFFFF
    classDef result fill:#312E81,stroke:#A5B4FC,color:#FFFFFF

    class A trigger
    class B,C,D,E,F process
    class G result
```

Workflow location:

```text
.github/workflows/ci.yml
```

The workflow runs tests and lint checks on repository updates. Its current status can be checked in the repository's Actions tab.

[![View GitHub Actions](https://img.shields.io/badge/GitHub_Actions-View_Workflows-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform/actions)

---

## 10 — Quick Start

### Prerequisites

- Python 3.11 or newer.
- PostgreSQL.
- Git.
- PowerShell on Windows (or an equivalent terminal).

### Step 1 — Clone the repository

```powershell
git clone https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform.git

cd ATLAS-Cloud-Intelligence-Platform
```

### Step 2 — Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3 — Install dependencies

```powershell
python -m pip install --upgrade pip

python -m pip install -e ".[dev]"
```

### Step 4 — Configure environment variables

Create a local `.env` file using `.env.example` as a template.

Example configuration:

```env
DATABASE_URL=postgresql+psycopg://YOUR_DB_USER:YOUR_DB_PASSWORD@localhost:5432/YOUR_DB_NAME
```

Replace the placeholders with your own PostgreSQL credentials.

**Important:** Never commit `.env`, database passwords, API keys, or other secrets to GitHub.

### Step 5 — Apply database migrations

```powershell
alembic upgrade head
```

### Step 6 — Start the API

```powershell
uvicorn atlas_api.main:app --reload --app-dir services/control-plane/src
```

### Step 7 — Explore the API

Open:

- API documentation: http://127.0.0.1:8000/docs
- Root endpoint: http://127.0.0.1:8000/
- Liveness endpoint: http://127.0.0.1:8000/health/live
- Readiness endpoint: http://127.0.0.1:8000/health/ready

---

## 11 — Engineering Principles

ATLAS is structured around practical backend and platform-engineering principles.

| Principle | Application in ATLAS |
|---|---|
| Separation of concerns | API, schemas, database models, and persistence are separated |
| Input validation | Pydantic validates incoming requests |
| Explicit state transitions | Lifecycle operations enforce allowed statuses |
| Environment governance | Production requests follow an approval path |
| Persistence | Deployment requests are stored in PostgreSQL |
| Schema evolution | Alembic manages database migrations |
| Testability | Database dependencies can be overridden in tests |
| Reliability | Error handling and transaction rollback are tested |
| Maintainability | Ruff checks import organization and code quality |
| Reproducibility | Dependencies and project configuration are declared |

---

## 12 — Roadmap

The following capabilities are potential future extensions. They are not represented as completed features.

- [ ] Authentication and role-based access control.
- [ ] Secure production approval permissions.
- [ ] Real Kubernetes deployment integration.
- [ ] Cloud-provider integrations.
- [ ] Asynchronous deployment workers.
- [ ] Retry policies and idempotency controls.
- [ ] Audit logs and deployment history.
- [ ] Metrics, dashboards, and distributed tracing.
- [ ] Secrets-management integration.
- [ ] Deployment rollback orchestration.
- [ ] Integration and load testing.
- [ ] Infrastructure-as-code automation.

---

## 13 — Repository

<div align="center">

### Explore ATLAS on GitHub

[![GitHub Repository](https://img.shields.io/badge/Repository-ATLAS-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform)

[![Source Code](https://img.shields.io/badge/Explore-Source_Code-0A66C2?style=for-the-badge)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform/tree/main/services/control-plane/src)
[![Issues](https://img.shields.io/badge/Contribute-Issues-orange?style=for-the-badge&logo=github)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform/issues)

</div>

---

## 14 — Author

**Akanksha Deshmukh**

Software Engineer | Backend Development | Cloud & Platform Engineering

Interested in building reliable backend systems, well-designed APIs, database-driven applications, and scalable platform infrastructure.

[![GitHub](https://img.shields.io/badge/GitHub-akankshad1712-181717?style=flat-square&logo=github)](https://github.com/akankshad1712)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/akanksha-deshmukh-26210b244/)

---

<div align="center">

**ATLAS — Engineering the control plane behind reliable deployments.**

<sub>Built with Python · FastAPI · PostgreSQL · SQLAlchemy · Pytest</sub>

</div>

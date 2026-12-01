
<div align="center">

# ATLAS
### Cloud Intelligence & Reliability Platform

**A backend control plane for deployment management, environment governance, and application reliability.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=flat-square)](https://sqlalchemy.org/)
[![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=flat-square&logo=pytest&logoColor=white)](https://pytest.org/)
[![CI](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform/actions/workflows/ci.yml/badge.svg)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform/actions)

[**Architecture**](#architecture) · [**Features**](#core-capabilities) · [**API**](#api-reference) · [**Setup**](#getting-started)

</div>

---

## Overview

ATLAS is a Python-based backend control plane that manages application deployment requests through a structured, environment-aware lifecycle.

It provides REST APIs for deployment registration, request validation, production approval, lifecycle transitions, and persistent deployment tracking.

The platform demonstrates backend engineering principles used in cloud and platform engineering systems: separation of concerns, explicit state management, database persistence, transaction handling, automated testing, and continuous integration.

## Architecture

```mermaid
flowchart TB
    A["API Consumer"] --> B["FastAPI Control Plane"]
    B --> C["Pydantic Validation"]
    C --> D["Environment Governance"]
    D --> E["Deployment Lifecycle"]
    E --> F["SQLAlchemy ORM"]
    F --> G[("PostgreSQL")]

    H["Pytest Test Suite"] -.-> B
    H -.-> E
    I["GitHub Actions"] --> H
    I --> J["Ruff Code Quality"]

    classDef api fill:#123B55,stroke:#38BDF8,color:#FFFFFF
    classDef logic fill:#26345D,stroke:#818CF8,color:#FFFFFF
    classDef data fill:#164E46,stroke:#34D399,color:#FFFFFF
    classDef quality fill:#49351B,stroke:#FBBF24,color:#FFFFFF

    class A,B,C api
    class D,E,F logic
    class G data
    class H,I,J quality
```

### Deployment lifecycle

```mermaid
flowchart TD
    A["Submit Deployment Request"] --> B{"Input Valid?"}
    B -->|No| C["Validation Error"]
    B -->|Yes| D{"Target Environment"}
    D -->|Production| E["Awaiting Approval"]
    D -->|Development / Staging| F["Accepted"]
    E --> G["Approve Request"]
    G --> H["Approved"]
    F --> I["Start Deployment"]
    H --> I
    I --> J["Provisioning"]
    J --> K{"Completion Result"}
    K -->|Success| L["Deployed"]
    K -->|Failure| M["Failed"]

    classDef start fill:#123B55,stroke:#38BDF8,color:#FFFFFF
    classDef process fill:#164E46,stroke:#34D399,color:#FFFFFF
    classDef decision fill:#49351B,stroke:#FBBF24,color:#FFFFFF
    classDef terminal fill:#26345D,stroke:#818CF8,color:#FFFFFF

    class A start
    class E,F,G,H,I,J process
    class B,D,K decision
    class C,L,M terminal
```

## Core Capabilities

| Capability | Implementation |
|---|---|
| Deployment management | Create and retrieve deployment requests |
| Request validation | Pydantic schemas and field constraints |
| Environment governance | Separate production and non-production workflows |
| Approval workflow | Explicit production approval |
| Lifecycle management | Controlled deployment state transitions |
| Persistent storage | PostgreSQL with SQLAlchemy |
| Schema management | Version-controlled Alembic migrations |
| Health monitoring | Liveness and database readiness endpoints |
| Error handling | HTTP errors, transaction rollback, and validation |
| Automated verification | Pytest, TestClient, and coverage |
| Code quality | Ruff linting |
| Continuous integration | GitHub Actions |

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.12 |
| Backend | FastAPI, REST API Design, Pydantic |
| Database | PostgreSQL, SQL |
| ORM & Migrations | SQLAlchemy, Alembic |
| Database Connectivity | Psycopg 3 |
| Testing | Pytest, FastAPI TestClient, HTTPX, pytest-cov |
| Code Quality | Ruff |
| DevOps & CI | Git, GitHub Actions |
| Development | Linux-compatible Python tooling, PowerShell |

## API Reference

**Base URL:** `http://127.0.0.1:8000`

**Interactive documentation:** `http://127.0.0.1:8000/docs`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API root |
| GET | `/health/live` | Liveness check |
| GET | `/health/ready` | Database readiness |
| GET | `/api/v1/catalog` | Deployment catalog |
| POST | `/api/v1/deployments` | Create deployment request |
| GET | `/api/v1/deployments/{request_id}` | Retrieve deployment |
| POST | `/api/v1/deployments/{request_id}/approve` | Approve production request |
| POST | `/api/v1/deployments/{request_id}/start` | Start deployment lifecycle |
| POST | `/api/v1/deployments/{request_id}/complete` | Complete deployment lifecycle |

### Request example

`POST /api/v1/deployments`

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

**Supported runtimes:** `python`, `java`, `go`

**Supported environments:** `development`, `staging`, `production`

### Lifecycle states

| State | Description |
|---|---|
| `awaiting_approval` | Production request awaiting approval |
| `accepted` | Non-production request accepted |
| `approved` | Production request approved |
| `provisioning` | Deployment lifecycle started |
| `deployed` | Successful completion |
| `failed` | Unsuccessful completion |

## Database Design

The deployment request model stores:

| Field | Description |
|---|---|
| `id` | UUID primary identifier |
| `application` | Application name |
| `runtime` | Application runtime |
| `environment` | Deployment environment |
| `replicas` | Requested replica count |
| `cpu_request` | CPU resource request |
| `memory_request` | Memory resource request |
| `owner_email` | Request owner |
| `status` | Deployment lifecycle state |
| `created_at` | Creation timestamp |

Database migrations are managed using Alembic. A status index supports deployment-state queries.

## Testing & Quality

The backend includes automated tests for API behavior, database configuration, lifecycle operations, and error handling.

<details>
<summary><strong>Latest local test results</strong></summary>

| Test module | Tests |
|---|---:|
| `test_api.py` | 25 |
| `test_database.py` | 2 |
| `test_error_handling.py` | 6 |
| **Total** | **33 passed** |

**Measured statement coverage: 100%**

```text
Total statements: 175
Missed statements: 0
Statement coverage: 100%
Tests passed: 33
```

Coverage applies to the measured `atlas_api` package. It does not represent branch coverage.

</details>

### Run verification

```powershell
python -m pytest -q
```

```powershell
python -m pytest --cov=atlas_api --cov-report=term-missing
```

```powershell
ruff check .
```

GitHub Actions automates dependency installation, test execution, and lint checks on repository updates.

## Project Structure

```text
ATLAS-Cloud-Intelligence-Platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── alembic/
│   ├── versions/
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
├── docs/
├── infra/
├── observability/
├── platform/
├── security/
│
├── .env.example
├── .gitignore
├── alembic.ini
├── Dockerfile
├── LICENSE
├── Makefile
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL
- Git

### 1. Clone the repository

```powershell
git clone https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform.git

cd ATLAS-Cloud-Intelligence-Platform
```

### 2. Create and activate virtual environment

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip

python -m pip install -e ".[dev]"
```

### 4. Configure database

Create a `.env` file using `.env.example` as the template.

```env
DATABASE_URL=postgresql+psycopg://YOUR_USER:YOUR_PASSWORD@localhost:5432/YOUR_DATABASE
```

Use your own PostgreSQL credentials. Never commit `.env` or database secrets.

### 5. Apply migrations

```powershell
alembic upgrade head
```

### 6. Start the application

```powershell
uvicorn atlas_api.main:app --reload --app-dir services/control-plane/src
```

### 7. Open API documentation

```text
http://127.0.0.1:8000/docs
```

## Engineering Scope

The current implementation provides a database-backed deployment control-plane workflow. Deployment provisioning is simulated; Kubernetes workload creation and cloud-provider provisioning are not yet implemented.

Production authentication, role-based authorization, and secured approval permissions are also future engineering work.

## Repository

<div align="center">

[![GitHub](https://img.shields.io/badge/VIEW_SOURCE_CODE-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/akankshad1712/ATLAS-Cloud-Intelligence-Platform)

**ATLAS — Building reliable foundations for cloud platform engineering.**

</div>


"""ATLAS control-plane API.

Validates deployment requests and stores them in PostgreSQL.
Deployment lifecycle transitions are simulated; actual infrastructure
provisioning is handled by a separate workflow.
"""

from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import text
from sqlalchemy.orm import Session

from atlas_api.database import SessionLocal
from atlas_api.models import DeploymentRequest as DeploymentRequestDB


app = FastAPI(
    title="ATLAS Control Plane",
    version="0.1.0",
    description="Self-service cloud platform engineering API.",
)


# --------------------------------------------------
# Database session dependency
# --------------------------------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --------------------------------------------------
# Request and response schemas
# --------------------------------------------------

class DeploymentRequest(BaseModel):
    application: str = Field(pattern=r"^[a-z][a-z0-9-]{2,30}$")
    runtime: Literal["python", "java", "go"]
    environment: Literal["development", "staging", "production"]
    replicas: int = Field(default=2, ge=1, le=10)
    cpu_request: str = "100m"
    memory_request: str = "128Mi"
    owner_email: str = Field(min_length=5, max_length=254)


class DeploymentOutcome(BaseModel):
    status: Literal["deployed", "failed"]


class DeploymentRecord(BaseModel):
    request_id: str
    status: Literal[
        "accepted",
        "awaiting_approval",
        "approved",
        "provisioning",
        "deployed",
        "failed",
    ] = "accepted"
    created_at: datetime
    request: DeploymentRequest
    note: str


# --------------------------------------------------
# Database record conversion
# --------------------------------------------------

def convert_to_response(
    record: DeploymentRequestDB,
) -> DeploymentRecord:

    request = DeploymentRequest(
        application=record.application,
        runtime=record.runtime,
        environment=record.environment,
        replicas=record.replicas,
        cpu_request=record.cpu_request,
        memory_request=record.memory_request,
        owner_email=record.owner_email,
    )

    if record.status == "awaiting_approval":
        note = "Production request is awaiting human approval."

    elif record.status == "approved":
        note = (
            "Production request approved. "
            "Infrastructure has not yet been provisioned."
        )

    elif record.status == "provisioning":
        note = (
            "Deployment provisioning workflow started. "
            "Infrastructure execution is not yet implemented."
        )

    elif record.status == "deployed":
        note = "Deployment marked as deployed."

    elif record.status == "failed":
        note = "Deployment marked as failed."

    else:
        note = (
            "Request validated and recorded. "
            "No infrastructure has been provisioned."
        )

    return DeploymentRecord(
        request_id=str(record.id),
        status=record.status,
        created_at=record.created_at,
        request=request,
        note=note,
    )


# --------------------------------------------------
# Health endpoints
# --------------------------------------------------

@app.get("/")
def root() -> dict[str, str]:
    return {
        "name": "ATLAS Control Plane",
        "version": "0.1.0",
        "docs": "/docs",
    }


@app.get("/health/live")
def liveness() -> dict[str, str]:
    return {"status": "alive"}


@app.get("/health/ready")
def readiness(
    db: Session = Depends(get_db),
) -> dict[str, str]:

    try:
        db.execute(text("SELECT 1"))
        return {"status": "ready"}

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        ) from exc


# --------------------------------------------------
# Platform catalog
# --------------------------------------------------

@app.get("/api/v1/catalog")
def catalog() -> dict[str, list[dict[str, str]]]:

    return {
        "runtimes": [
            {
                "id": "python",
                "description": "Python API workloads",
            },
            {
                "id": "java",
                "description": "Java / Spring Boot workloads",
            },
            {
                "id": "go",
                "description": "Go services",
            },
        ],
        "environments": [
            {
                "id": "development",
                "description": "Non-production sandbox",
            },
            {
                "id": "staging",
                "description": "Pre-production validation",
            },
            {
                "id": "production",
                "description": (
                    "Protected environment; approval required"
                ),
            },
        ],
    }


# --------------------------------------------------
# Create deployment request
# --------------------------------------------------

@app.post(
    "/api/v1/deployments",
    response_model=DeploymentRecord,
    status_code=202,
)
def request_deployment(
    payload: DeploymentRequest,
    db: Session = Depends(get_db),
) -> DeploymentRecord:

    requires_approval = payload.environment == "production"

    db_record = DeploymentRequestDB(
        id=uuid4(),
        application=payload.application,
        runtime=payload.runtime,
        environment=payload.environment,
        replicas=payload.replicas,
        cpu_request=payload.cpu_request,
        memory_request=payload.memory_request,
        owner_email=payload.owner_email,
        status=(
            "awaiting_approval"
            if requires_approval
            else "accepted"
        ),
    )

    try:
        db.add(db_record)
        db.commit()
        db.refresh(db_record)

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to save deployment request",
        ) from exc

    return convert_to_response(db_record)


# --------------------------------------------------
# Retrieve deployment request
# --------------------------------------------------

@app.get(
    "/api/v1/deployments/{request_id}",
    response_model=DeploymentRecord,
)
def get_deployment(
    request_id: str,
    db: Session = Depends(get_db),
) -> DeploymentRecord:

    try:
        deployment_uuid = UUID(request_id)

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid deployment request ID",
        )

    record = (
        db.query(DeploymentRequestDB)
        .filter(DeploymentRequestDB.id == deployment_uuid)
        .first()
    )

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Deployment request not found",
        )

    return convert_to_response(record)


# --------------------------------------------------
# Approve production deployment
# --------------------------------------------------

@app.post(
    "/api/v1/deployments/{request_id}/approve",
    response_model=DeploymentRecord,
)
def approve_deployment(
    request_id: str,
    db: Session = Depends(get_db),
) -> DeploymentRecord:

    try:
        deployment_uuid = UUID(request_id)

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid deployment request ID",
        )

    record = (
        db.query(DeploymentRequestDB)
        .filter(DeploymentRequestDB.id == deployment_uuid)
        .with_for_update()
        .first()
    )

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Deployment request not found",
        )

    if record.environment != "production":
        raise HTTPException(
            status_code=400,
            detail="Only production deployments require approval",
        )

    if record.status != "awaiting_approval":
        raise HTTPException(
            status_code=409,
            detail="Deployment is not awaiting approval",
        )

    try:
        record.status = "approved"
        db.commit()
        db.refresh(record)

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to approve deployment",
        ) from exc

    return convert_to_response(record)


# --------------------------------------------------
# Start deployment workflow
# --------------------------------------------------

@app.post(
    "/api/v1/deployments/{request_id}/start",
    response_model=DeploymentRecord,
)
def start_deployment(
    request_id: str,
    db: Session = Depends(get_db),
) -> DeploymentRecord:

    try:
        deployment_uuid = UUID(request_id)

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid deployment request ID",
        )

    record = (
        db.query(DeploymentRequestDB)
        .filter(DeploymentRequestDB.id == deployment_uuid)
        .with_for_update()
        .first()
    )

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Deployment request not found",
        )

    allowed_statuses = ["approved", "accepted"]

    if record.status not in allowed_statuses:
        raise HTTPException(
            status_code=409,
            detail=(
                "Deployment must be accepted or approved "
                "before starting"
            ),
        )

    try:
        record.status = "provisioning"
        db.commit()
        db.refresh(record)

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to start deployment",
        ) from exc

    return convert_to_response(record)


# --------------------------------------------------
# Complete deployment workflow
# --------------------------------------------------

@app.post(
    "/api/v1/deployments/{request_id}/complete",
    response_model=DeploymentRecord,
)
def complete_deployment(
    request_id: str,
    outcome: DeploymentOutcome,
    db: Session = Depends(get_db),
) -> DeploymentRecord:

    try:
        deployment_uuid = UUID(request_id)

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid deployment request ID",
        )

    record = (
        db.query(DeploymentRequestDB)
        .filter(DeploymentRequestDB.id == deployment_uuid)
        .with_for_update()
        .first()
    )

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Deployment request not found",
        )

    if record.status != "provisioning":
        raise HTTPException(
            status_code=409,
            detail="Only provisioning deployments can be completed",
        )

    try:
        record.status = outcome.status
        db.commit()
        db.refresh(record)

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to complete deployment",
        ) from exc

    return convert_to_response(record)

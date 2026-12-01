
from datetime import datetime, timezone
from types import SimpleNamespace
from uuid import uuid4

import atlas_api.main as main
from atlas_api.main import get_db


class FakeQuery:
    def __init__(self, record):
        self.record = record

    def filter(self, *args, **kwargs):
        return self

    def with_for_update(self):
        return self

    def first(self):
        return self.record


class FakeDB:
    def __init__(self, record=None, fail_execute=False):
        self.record = record
        self.fail_execute = fail_execute
        self.rollback_called = False
        self.close_called = False

    def execute(self, statement):
        if self.fail_execute:
            raise RuntimeError("Database unavailable")

    def add(self, record):
        pass

    def query(self, model):
        return FakeQuery(self.record)

    def commit(self):
        raise RuntimeError("Simulated database commit failure")

    def refresh(self, record):
        pass

    def rollback(self):
        self.rollback_called = True

    def close(self):
        self.close_called = True


def install_fake_db(client, fake_db):
    def override_get_db():
        yield fake_db

    client.app.dependency_overrides[get_db] = override_get_db


def make_record(status, environment="development"):
    return SimpleNamespace(
        id=uuid4(),
        application="payments-api",
        runtime="python",
        environment=environment,
        replicas=2,
        cpu_request="100m",
        memory_request="128Mi",
        owner_email="test@example.com",
        status=status,
        created_at=datetime.now(timezone.utc),
    )


def test_get_db_closes_session(monkeypatch):
    fake_db = FakeDB()

    monkeypatch.setattr(
        main,
        "SessionLocal",
        lambda: fake_db,
    )

    generator = get_db()

    assert next(generator) is fake_db

    generator.close()

    assert fake_db.close_called


def test_readiness_database_failure(client):
    fake_db = FakeDB(fail_execute=True)
    install_fake_db(client, fake_db)

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database is unavailable"


def test_create_deployment_database_failure(client):
    fake_db = FakeDB()
    install_fake_db(client, fake_db)

    response = client.post(
        "/api/v1/deployments",
        json={
            "application": "payments-api",
            "runtime": "python",
            "environment": "development",
            "replicas": 2,
            "owner_email": "test@example.com",
        },
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to save deployment request"
    assert fake_db.rollback_called


def test_approve_deployment_database_failure(client):
    record = make_record("awaiting_approval", "production")
    fake_db = FakeDB(record)
    install_fake_db(client, fake_db)

    response = client.post(
        f"/api/v1/deployments/{record.id}/approve"
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to approve deployment"
    assert fake_db.rollback_called


def test_start_deployment_database_failure(client):
    record = make_record("accepted")
    fake_db = FakeDB(record)
    install_fake_db(client, fake_db)

    response = client.post(
        f"/api/v1/deployments/{record.id}/start"
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to start deployment"
    assert fake_db.rollback_called


def test_complete_deployment_database_failure(client):
    record = make_record("provisioning")
    fake_db = FakeDB(record)
    install_fake_db(client, fake_db)

    response = client.post(
        f"/api/v1/deployments/{record.id}/complete",
        json={"status": "deployed"},
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to complete deployment"
    assert fake_db.rollback_called

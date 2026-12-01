
def test_health_endpoints(client):
    assert client.get("/health/live").json()["status"] == "alive"
    assert client.get("/health/ready").json()["status"] == "ready"


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "ATLAS Control Plane"


def test_catalog_has_supported_runtimes(client):
    response = client.get("/api/v1/catalog")
    assert response.status_code == 200
    assert {item["id"] for item in response.json()["runtimes"]} == {
        "python", "java", "go"
    }


def create_deployment(client, environment="development"):
    return client.post(
        "/api/v1/deployments",
        json={
            "application": "payments-api",
            "runtime": "python",
            "environment": environment,
            "replicas": 3,
            "owner_email": "test@example.com",
        },
    )


def test_create_development_deployment(client):
    response = create_deployment(client)
    assert response.status_code == 202
    assert response.json()["status"] == "accepted"


def test_production_request_requires_approval(client):
    response = create_deployment(client, "production")
    assert response.status_code == 202
    assert response.json()["status"] == "awaiting_approval"
    assert "human approval" in response.json()["note"]


def test_create_staging_deployment(client):
    response = create_deployment(client, "staging")
    assert response.status_code == 202
    assert response.json()["status"] == "accepted"


def test_invalid_deployment_payload(client):
    response = client.post(
        "/api/v1/deployments",
        json={
            "application": "INVALID NAME",
            "runtime": "ruby",
            "environment": "development",
            "replicas": 20,
            "owner_email": "test@example.com",
        },
    )
    assert response.status_code == 422


def test_get_deployment(client):
    created = create_deployment(client).json()
    response = client.get(
        f"/api/v1/deployments/{created['request_id']}"
    )
    assert response.status_code == 200
    assert response.json()["request"]["application"] == "payments-api"


def test_get_deployment_invalid_id(client):
    response = client.get("/api/v1/deployments/invalid-id")
    assert response.status_code == 400


def test_get_deployment_not_found(client):
    response = client.get(
        "/api/v1/deployments/00000000-0000-0000-0000-000000000001"
    )
    assert response.status_code == 404


def test_approve_production_deployment(client):
    created = create_deployment(client, "production").json()
    response = client.post(
        f"/api/v1/deployments/{created['request_id']}/approve"
    )
    assert response.status_code == 200
    assert response.json()["status"] == "approved"


def test_approve_invalid_id(client):
    response = client.post("/api/v1/deployments/invalid-id/approve")
    assert response.status_code == 400


def test_approve_missing_deployment(client):
    response = client.post(
        "/api/v1/deployments/00000000-0000-0000-0000-000000000001/approve"
    )
    assert response.status_code == 404


def test_approve_development_deployment(client):
    created = create_deployment(client).json()
    response = client.post(
        f"/api/v1/deployments/{created['request_id']}/approve"
    )
    assert response.status_code == 400


def test_duplicate_approval(client):
    created = create_deployment(client, "production").json()
    request_id = created["request_id"]

    client.post(f"/api/v1/deployments/{request_id}/approve")
    response = client.post(
        f"/api/v1/deployments/{request_id}/approve"
    )

    assert response.status_code == 409


def test_start_development_deployment(client):
    created = create_deployment(client).json()
    response = client.post(
        f"/api/v1/deployments/{created['request_id']}/start"
    )
    assert response.status_code == 200
    assert response.json()["status"] == "provisioning"


def test_start_production_before_approval(client):
    created = create_deployment(client, "production").json()
    response = client.post(
        f"/api/v1/deployments/{created['request_id']}/start"
    )
    assert response.status_code == 409


def test_start_invalid_id(client):
    response = client.post("/api/v1/deployments/invalid-id/start")
    assert response.status_code == 400


def test_start_missing_deployment(client):
    response = client.post(
        "/api/v1/deployments/00000000-0000-0000-0000-000000000001/start"
    )
    assert response.status_code == 404


def test_complete_deployment_successfully(client):
    created = create_deployment(client).json()
    request_id = created["request_id"]

    client.post(f"/api/v1/deployments/{request_id}/start")

    response = client.post(
        f"/api/v1/deployments/{request_id}/complete",
        json={"status": "deployed"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "deployed"
    assert "marked as deployed" in response.json()["note"]


def test_complete_deployment_with_failure(client):
    created = create_deployment(client).json()
    request_id = created["request_id"]

    client.post(f"/api/v1/deployments/{request_id}/start")

    response = client.post(
        f"/api/v1/deployments/{request_id}/complete",
        json={"status": "failed"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "failed"
    assert "marked as failed" in response.json()["note"]


def test_complete_invalid_id(client):
    response = client.post(
        "/api/v1/deployments/invalid-id/complete",
        json={"status": "deployed"},
    )
    assert response.status_code == 400


def test_complete_missing_deployment(client):
    response = client.post(
        "/api/v1/deployments/00000000-0000-0000-0000-000000000001/complete",
        json={"status": "deployed"},
    )
    assert response.status_code == 404


def test_complete_before_starting(client):
    created = create_deployment(client).json()
    response = client.post(
        f"/api/v1/deployments/{created['request_id']}/complete",
        json={"status": "deployed"},
    )
    assert response.status_code == 409


def test_complete_invalid_outcome(client):
    created = create_deployment(client).json()
    request_id = created["request_id"]

    client.post(f"/api/v1/deployments/{request_id}/start")

    response = client.post(
        f"/api/v1/deployments/{request_id}/complete",
        json={"status": "running"},
    )

    assert response.status_code == 422

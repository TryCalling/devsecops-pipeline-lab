from __future__ import annotations

from fastapi.testclient import TestClient

from devsecops_pipeline_lab.api import create_app

client = TestClient(create_app())


def test_health_endpoints() -> None:
    live = client.get("/api/v1/health/live")
    ready = client.get("/api/v1/health/ready")

    assert live.status_code == 200
    assert ready.status_code == 200
    assert live.json() == {"status": "ok"}
    assert ready.json() == {"status": "ready"}


def test_info_and_security_headers() -> None:
    response = client.get("/api/v1/info")

    assert response.status_code == 200
    assert response.json()["service"] == "DevSecOps Pipeline Lab"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Request-ID"]

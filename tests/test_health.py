from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint_reports_unconfigured_integrations_safely() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert set(payload["integrations"]) == {"openai", "xai", "supabase"}
    assert all(
        value in {"configured", "not_configured"}
        for value in payload["integrations"].values()
    )
    assert "key" not in response.text.lower()

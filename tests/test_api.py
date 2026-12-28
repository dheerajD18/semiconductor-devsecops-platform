from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_health_endpoint_reports_ready():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_overview_discloses_unconfigured_scanners():
    response = client.get("/api/overview")

    assert response.status_code == 200
    overview = response.json()
    assert len(overview["integrations"]) == 10
    scanners = {
        item["name"]: item["status"]
        for item in overview["integrations"]
        if item["name"] in {"SonarQube", "Trivy"}
    }
    assert scanners == {
        "SonarQube": "configure credentials",
        "Trivy": "configure credentials",
    }


def test_dashboard_and_prometheus_metrics_are_served():
    assert "SiliconOps" in client.get("/").text

    metrics = client.get("/metrics")
    assert metrics.status_code == 200
    assert "http_requests_total" in metrics.text

import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"TaskFlow API" in res.data


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "healthy"
    assert "uptime_seconds" in data


def test_metrics(client):
    res = client.get("/metrics")
    assert res.status_code == 200
    assert b"app_requests_total" in res.data
    assert b"app_uptime_seconds" in res.data


def test_tasks_get_and_post(client):
    res = client.get("/api/tasks")
    assert res.status_code == 200
    assert len(res.get_json()["tasks"]) >= 1

    res = client.post("/api/tasks", json={"title": "Test CI/CD"})
    assert res.status_code == 201
    assert res.get_json()["title"] == "Test CI/CD"


def test_tasks_post_validation(client):
    res = client.post("/api/tasks", json={})
    assert res.status_code == 400

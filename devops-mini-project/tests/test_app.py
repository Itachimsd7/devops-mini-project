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
    client.get("/health")
    res = client.get("/metrics")
    assert res.status_code == 200
    assert b"app_requests_total" in res.data
    assert b"app_endpoint_requests_total" in res.data
    assert b"app_endpoint_latency_seconds_sum" in res.data


def test_tasks_crud(client):
    # GET all
    res = client.get("/api/tasks")
    assert res.status_code == 200
    assert len(res.get_json()["tasks"]) >= 1

    # POST create
    res = client.post("/api/tasks", json={"title": "Test CI/CD", "done": False})
    assert res.status_code == 201
    created = res.get_json()
    task_id = created["id"]
    assert created["title"] == "Test CI/CD"

    # GET single
    res = client.get(f"/api/tasks/{task_id}")
    assert res.status_code == 200
    assert res.get_json()["id"] == task_id

    # PUT update
    res = client.put(f"/api/tasks/{task_id}", json={"title": "Updated CI/CD", "done": True})
    assert res.status_code == 200
    assert res.get_json()["title"] == "Updated CI/CD"
    assert res.get_json()["done"] is True

    # DELETE
    res = client.delete(f"/api/tasks/{task_id}")
    assert res.status_code == 200
    assert res.get_json()["deleted"] == task_id

    # GET deleted -> 404
    res = client.get(f"/api/tasks/{task_id}")
    assert res.status_code == 404


def test_tasks_errors(client):
    assert client.post("/api/tasks", json={}).status_code == 400
    assert client.post("/api/tasks", data="bad", content_type="text/plain").status_code == 400
    assert client.put("/api/tasks/9999", json={"title": "x"}).status_code == 404
    assert client.put("/api/tasks/1", json={"title": ""}).status_code == 400
    assert client.delete("/api/tasks/9999").status_code == 404

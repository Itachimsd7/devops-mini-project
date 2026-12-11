# TaskFlow API — End-to-End DevOps Mini Project

A lightweight Flask REST API demonstrating an end-to-end DevOps pipeline: **Git**, **Automated Testing (`pytest`)**, **CI/CD (GitHub Actions)**, **Containerization (Docker + Gunicorn)**, **Deployment (Docker Compose)**, and **Monitoring (Prometheus + Grafana)**.

## Endpoints
- `GET /` — Service status page
- `GET /health` — Health check JSON (`status`, `uptime_seconds`)
- `GET /metrics` — Prometheus metrics (`app_requests_total`, `app_endpoint_requests_total`, `app_endpoint_latency_seconds_sum`, `app_uptime_seconds`, `app_tasks_total`)
- `GET /api/tasks` — List all tasks
- `POST /api/tasks` — Create task (`{"title": "...", "done": false}`)
- `GET /api/tasks/<id>` — Get task by ID
- `PUT /api/tasks/<id>` — Update task
- `DELETE /api/tasks/<id>` — Delete task

## Quick Start (Local)
```bash
cd devops-mini-project
pip install -r requirements.txt
python -m pytest -v
python app.py
```

## Deploy with Docker Compose
```powershell
cd devops-mini-project
./deploy.ps1
```
- **App (Local / LAN)**: `http://localhost:5000` / `http://192.168.31.17:5000`
- **Prometheus**: `http://localhost:9090`
- **Grafana**: `http://localhost:3000` (login: `admin` / `admin`)

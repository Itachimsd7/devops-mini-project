# DevOps Mini Project Report: End-to-End CI/CD Pipeline for TaskFlow API

## 1. Objective
Design and demonstrate an end-to-end DevOps pipeline covering **version control (Git)**, **automated build & testing (pytest + GitHub Actions)**, **containerization (Docker & Docker Compose)**, **deployment**, and **basic monitoring (`/health`, `/metrics`, Prometheus, and Python health monitor)**.

## 2. System Architecture
```text
Developer (Git) ──▶ GitHub Actions (Test & Build) ──▶ Docker Container (TaskFlow API :5000)
                                                               │
                                                               ▼
                                                    Monitoring (Prometheus :9090 / monitor.py)
```

## 3. Components Implemented
| Stage | Tool / File | Purpose |
| :--- | :--- | :--- |
| **Application** | `app.py` | Flask REST API (`/`, `/health`, `/metrics`, `/api/tasks`) |
| **Automated Test** | `tests/test_app.py` | 5 pytest unit/integration tests |
| **Containerization** | `Dockerfile`, `docker-compose.yml` | Python 3.12-slim image with `HEALTHCHECK` & multi-service setup |
| **CI/CD Pipeline** | `.github/workflows/ci-cd.yml` | Runs `pytest` on push/PR, builds Docker image, runs smoke test |
| **Monitoring** | `monitoring/prometheus.yml`, `monitoring/monitor.py` | Scrapes Prometheus metrics & polls `/health` |

## 4. Pipeline Stages
1. **Source Control (Git)**: Code is tracked in Git with structured commits.
2. **Automated Build & Test**: Every push/PR triggers GitHub Actions to install dependencies (`requirements.txt`) and run `pytest -v`.
3. **Containerization**: `Dockerfile` packages `app.py` on `python:3.12-slim` with a built-in `HEALTHCHECK`.
4. **Deployment**: `docker-compose.yml` orchestrates `taskflow-app` (port `5000`) and `prometheus` (port `9090`).
5. **Monitoring**: `/metrics` exposes `app_requests_total`, `app_uptime_seconds`, and `app_tasks_total`; `monitor.py` performs live health & metric checks.

## 5. Conclusion
The pipeline automates code validation, packaging, deployment, and observability, reducing manual errors and ensuring consistent releases.

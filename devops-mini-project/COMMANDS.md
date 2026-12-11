# DevOps Mini Project — Sequential Commands Reference

```bash
# 1. Navigate to the repository root
cd /c/Users/notso/GitPractice

# 2. Check Git status and current branch
git status
git branch

# 3. Create and switch to a feature branch for updates
git checkout -b feature/devops-pipeline

# 4. Run automated unit and integration tests
cd devops-mini-project
python -m pytest -v

# 5. Build and start the full stack (Flask+Gunicorn, Prometheus, Grafana)
docker compose up -d --build

# 6. Check running container status
docker compose ps

# 7. Verify application endpoints with curl
curl -s http://localhost:5000/health
curl -s http://localhost:5000/api/tasks
curl -s -X POST http://localhost:5000/api/tasks -H "Content-Type: application/json" -d '{"title":"Demo Task"}'
curl -s http://localhost:5000/metrics | head -n 20

# 8. Verify Prometheus target is UP
curl -s http://localhost:9090/api/v1/targets

# 9. Stage and commit all changes on the feature branch
cd /c/Users/notso/GitPractice
git add .
git commit -m "Complete end-to-end DevOps pipeline with CRUD, Gunicorn, Grafana, CI, and docs"

# 10. Switch to main (or master) and merge the feature branch
git checkout -B main
git merge feature/devops-pipeline

# 11. Add GitHub remote and push (replace <USER>/<REPO> with your GitHub repo)
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

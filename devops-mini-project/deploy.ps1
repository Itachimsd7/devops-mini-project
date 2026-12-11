# Deploy TaskFlow API, Prometheus, and Grafana locally via Docker Compose
Set-Location $PSScriptRoot
python -m pytest -v
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
docker compose up -d --build
docker compose ps
Write-Host "App: http://localhost:5000 (LAN: http://192.168.31.17:5000)"
Write-Host "Prometheus: http://localhost:9090"
Write-Host "Grafana: http://localhost:3000 (admin/admin)"

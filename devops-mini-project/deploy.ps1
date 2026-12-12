# Deploy TaskFlow API, Prometheus, and Grafana locally via Docker Compose
Set-Location $PSScriptRoot
python -m pytest -v
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
docker info > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Docker Desktop is not running. Please start Docker Desktop and wait until it says 'Engine running', then re-run ./deploy.ps1." -ForegroundColor Red
    exit 1
}
docker compose up -d --build
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
docker compose ps
Write-Host "App: http://localhost:5000 (LAN: http://192.168.31.17:5000)"
Write-Host "Prometheus: http://localhost:9090"
Write-Host "Grafana: http://localhost:3000 (admin/admin)"

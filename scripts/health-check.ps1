# Docker Health Check Script
# Verifies all services are running and responding

Write-Host "Checking service health..." -ForegroundColor Cyan

$services = @(
    @{Name="app-a"; Url="http://localhost:8000/"; Expected="Hello"},
    @{Name="app-b"; Url="http://localhost:8001/"; Expected="Hello"},
    @{Name="app-c"; Url="http://localhost:8002/"; Expected="Hello"},
    @{Name="Prometheus"; Url="http://localhost:9090/-/healthy"; Expected=""},
    @{Name="Grafana"; Url="http://localhost:3000/api/health"; Expected=""},
    @{Name="Loki"; Url="http://localhost:3100/ready"; Expected=""}
)

foreach ($service in $services) {
    try {
        $response = Invoke-WebRequest -Uri $service.Url -TimeoutSec 5 -ErrorAction SilentlyContinue
        if ($response.StatusCode -eq 200) {
            Write-Host "  [OK] $($service.Name) is healthy" -ForegroundColor Green
        } else {
            Write-Host "  [WARN] $($service.Name) returned status $($response.StatusCode)" -ForegroundColor Yellow
        }
    } catch {
        Write-Host "  [FAIL] $($service.Name) is not responding" -ForegroundColor Red
    }
}

Write-Host "`nService check complete." -ForegroundColor Cyan

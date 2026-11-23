#!/bin/bash
# Health check script for Linux/Mac
# Verifies all services are running and responding

echo "Checking service health..."

check_service() {
    local name=$1
    local url=$2
    local status=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 5 "$url" 2>/dev/null)
    if [ "$status" = "200" ]; then
        echo "  [OK] $name is healthy"
    else
        echo "  [FAIL] $name returned status $status"
    fi
}

check_service "app-a" "http://localhost:8000/"
check_service "app-b" "http://localhost:8001/"
check_service "app-c" "http://localhost:8002/"
check_service "Prometheus" "http://localhost:9090/-/healthy"
check_service "Grafana" "http://localhost:3000/api/health"
check_service "Loki" "http://localhost:3100/ready"

echo ""
echo "Service check complete."

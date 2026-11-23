#!/bin/bash
# Generate sample traffic to populate dashboards
# Usage: bash scripts/generate-traffic.sh [duration_seconds]

DURATION=${1:-60}
BASE_URL="http://localhost:8000"

echo "Generating traffic for ${DURATION} seconds..."
echo "Target: ${BASE_URL}"

END_TIME=$(($(date +%s) + DURATION))

while [ $(date +%s) -lt $END_TIME ]; do
    # Mix of different endpoints
    curl -s -o /dev/null "${BASE_URL}/"
    curl -s -o /dev/null "${BASE_URL}/items/1?q=test"
    curl -s -o /dev/null "${BASE_URL}/random_status"
    curl -s -o /dev/null "${BASE_URL}/cpu_task"
    curl -s -o /dev/null "${BASE_URL}/chain"

    # Random sleep between 0.1 and 1 second
    sleep 0.$((RANDOM % 10))
done

echo "Traffic generation complete."

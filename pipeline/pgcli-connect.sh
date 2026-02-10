#!/bin/bash
# Convenience script to connect to pgcli in the Docker container

set -e

# Source environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '#' | xargs)
fi

# Default values
CONTAINER_NAME="${1:-dezoomcamp-workspace}"
DB_HOST="${2:-postgres}"
DB_USER="${3:-${POSTGRES_USER:-postgres}}"
DB_NAME="${4:-${POSTGRES_DB:-ny_taxi}}"
DB_PASSWORD="${POSTGRES_PASSWORD:-postgres}"

echo "Connecting to pgcli..."
echo "Container: $CONTAINER_NAME"
echo "Host: $DB_HOST"
echo "User: $DB_USER"
echo "Database: $DB_NAME"
echo ""

docker exec -it "$CONTAINER_NAME" env PGPASSWORD="$DB_PASSWORD" pgcli \
    -h "$DB_HOST" \
    -U "$DB_USER" \
    -d "$DB_NAME"

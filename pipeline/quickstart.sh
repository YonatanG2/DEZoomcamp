#!/bin/bash
# Quick start script for DEZoomcamp Docker setup

set -e

echo "🚀 DEZoomcamp Docker Quick Start"
echo "=================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

echo "✅ Docker found"

# Check if docker-compose is available
if docker-compose --version &> /dev/null; then
    DOCKER_COMPOSE="docker-compose"
elif docker compose version &> /dev/null; then
    DOCKER_COMPOSE="docker compose"
else
    echo "❌ Docker Compose is not available"
    exit 1
fi

echo "✅ Docker Compose found"
echo ""

# Navigate to pipeline directory
cd "$(dirname "$0")"

echo "📁 Working directory: $(pwd)"
echo ""

# Display environment configuration
echo "⚙️  Environment Configuration:"
echo "   - Python: 3.13 (from Dockerfile)"
echo "   - JupyterLab: http://localhost:${JUPYTER_PORT:-8888}"
echo "   - PostgreSQL: localhost:${POSTGRES_PORT:-5432} (from .env)"
echo "   - pgAdmin: http://localhost:${PGADMIN_PORT:-5050}"
echo ""

# Check if containers are already running
if $DOCKER_COMPOSE ps 2>/dev/null | grep -q "dezoomcamp-postgres"; then
    echo "⚠️  Containers are already running"
    echo ""
    echo "Running containers:"
    $DOCKER_COMPOSE ps
    echo ""
    read -p "Do you want to restart them? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Restarting containers..."
        $DOCKER_COMPOSE down
    else
        echo "Using existing containers"
        exit 0
    fi
fi

# Build and start containers
echo "🔨 Building Docker images..."
$DOCKER_COMPOSE build --no-cache 2>&1 | tail -20

echo ""
echo "🎬 Starting containers..."
$DOCKER_COMPOSE up -d

# Wait for services to be ready
echo ""
echo "⏳ Waiting for services to be ready..."
sleep 5

# Check PostgreSQL
echo ""
echo "🔍 Checking PostgreSQL..."
if $DOCKER_COMPOSE exec -T postgres pg_isready -U postgres &> /dev/null; then
    echo "✅ PostgreSQL is ready"
else
    echo "⏳ PostgreSQL is starting... please wait"
fi

# Display nextfor steps
echo ""
echo "✅ All services are starting!"
echo ""
echo "📝 Next Steps:"
echo "   1. JupyterLab:  http://localhost:${JUPYTER_PORT:-8888}"
echo "   2. pgAdmin:     http://localhost:${PGADMIN_PORT:-5050}"
echo ""
echo "🔌 Connect to PostgreSQL:"
echo "   • From host: psql -h localhost -U postgres -d ny_taxi"
echo "   • From container: ./pgcli-connect.sh"
echo "   • Database helper: python db_helper.py test"
echo ""
echo "📚 For more information, see DOCKER_SETUP.md"
echo ""

# Show logs
echo "📋 Service Logs (last 20 lines):"
echo "=================================="
$DOCKER_COMPOSE logs --tail=20

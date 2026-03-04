#!/bin/bash
set -e

echo "🚀 Drug Discovery Pipeline Deployment Script"
echo "=============================================="

# Check prerequisites
echo "Checking prerequisites..."
docker --version || { echo "Docker not installed"; exit 1; }
docker-compose --version || { echo "Docker Compose not installed"; exit 1; }

# Create necessary directories
echo "Creating directories..."
mkdir -p data/cache results configs logs

# Set permissions
echo "Setting permissions..."
chmod -R 755 data results logs

# Build and start services
echo "Building and starting services..."
docker-compose build --no-cache
docker-compose up -d

# Wait for services to be ready
echo "Waiting for services to be ready..."
sleep 10

# Check health
echo "Checking service health..."
docker-compose ps

# Run migrations if needed
echo "Running database migrations..."
docker-compose exec -T api python -c "from service.database import init_db; init_db()" || true

echo ""
echo "✅ Deployment complete!"
echo ""
echo "Services:"
echo "  - API: http://localhost:8000"
echo "  - API Docs: http://localhost:8000/docs"
echo "  - Redis: localhost:6379"
echo ""
echo "Logs: docker-compose logs -f"
echo "Stop: docker-compose down"
echo ""

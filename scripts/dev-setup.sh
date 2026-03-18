#!/bin/bash

# FastAPI Todo Management Application - Local Development Setup Script

set -e

echo "🔧 Setting up local development environment for FastAPI Todo Management Application..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if docker-compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    echo "   Visit: https://docs.docker.com/compose/install/"
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cat > .env << EOF
# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/todo_db

# Redis Configuration (optional)
REDIS_URL=redis://localhost:6379

# Application Configuration
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
ENVIRONMENT=development
EOF
    echo "✅ .env file created successfully!"
else
    echo "✅ .env file already exists."
fi

# Start services using Docker Compose
echo "🐳 Starting services with Docker Compose..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 30

# Check if services are running
echo "🔍 Checking service status..."
docker-compose ps

echo ""
echo "🎉 Local development environment is ready!"
echo ""
echo "📝 Available services:"
echo "  - FastAPI Application: http://localhost:8000"
echo "  - PostgreSQL Database: localhost:5432 (postgres/postgres)"
echo "  - Redis Cache: localhost:6379"
echo ""
echo "📚 API Documentation:"
echo "  - Swagger UI: http://localhost:8000/docs"
echo "  - ReDoc: http://localhost:8000/redoc"
echo ""
echo "🛠️  Development commands:"
echo "  - View logs: docker-compose logs -f"
echo "  - Stop services: docker-compose down"
echo "  - Restart services: docker-compose restart"
echo "  - Run tests: docker-compose exec web python -m pytest"
echo ""
echo "🚀 Happy coding!"
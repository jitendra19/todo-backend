# FastAPI Todo Management Application

A complete, production-ready Todo Management API built with FastAPI, PostgreSQL, and AWS deployment configuration. This project demonstrates modern Python web development practices including authentication, database management, containerization, and cloud deployment.

## 🚀 Features

- **JWT Authentication**: Secure user registration and login with JWT tokens
- **CRUD Operations**: Complete Create, Read, Update, Delete functionality for todos
- **PostgreSQL Database**: Production-ready database with SQLAlchemy ORM
- **Docker Support**: Containerized application for easy deployment
- **AWS Deployment**: Complete CloudFormation template for AWS ECS Fargate
- **API Documentation**: Auto-generated Swagger UI and ReDoc documentation
- **Environment Configuration**: Support for different environments (dev, staging, prod)
- **Health Checks**: Built-in health checks for production monitoring

## 📋 API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get JWT token

### Todo Management
- `GET /todos/` - Get all todos for authenticated user
- `POST /todos/` - Create a new todo
- `GET /todos/{todo_id}` - Get a specific todo
- `PUT /todos/{todo_id}` - Update a todo
- `DELETE /todos/{todo_id}` - Delete a todo

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python 3.10)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT with bcrypt password hashing
- **Containerization**: Docker & Docker Compose
- **Cloud Deployment**: AWS ECS Fargate with CloudFormation
- **Load Balancing**: AWS Application Load Balancer
- **Monitoring**: AWS CloudWatch Logs

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fastapi-todo-app
   ```

2. **Set up local environment**
   ```bash
   chmod +x scripts/dev-setup.sh
   ./scripts/dev-setup.sh
   ```

3. **Access the application**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Manual Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

## ☁️ AWS Deployment

### Prerequisites
- AWS CLI configured with appropriate permissions
- Docker installed
- ECR repository permissions

### Deploy to AWS

1. **Make deployment script executable**
   ```bash
   chmod +x scripts/deploy.sh
   ```

2. **Run deployment script**
   ```bash
   ./scripts/deploy.sh
   ```

3. **Wait for deployment to complete** (5-10 minutes)

4. **Access your application**
   - The script will output the application URL
   - API documentation will be available at `/docs`

### Manual AWS Deployment

1. **Build and push Docker image**
   ```bash
   docker build -t fastapi-todo-app .
   aws ecr create-repository --repository-name fastapi-todo-app
   aws ecr get-login-password | docker login --username AWS --password-stdin <account-id>.dkr.ecr.<region>.amazonaws.com
   docker tag fastapi-todo-app <account-id>.dkr.ecr.<region>.amazonaws.com/fastapi-todo-app:latest
   docker push <account-id>.dkr.ecr.<region>.amazonaws.com/fastapi-todo-app:latest
   ```

2. **Deploy CloudFormation stack**
   ```bash
   aws cloudformation deploy \
       --template-file aws/cloudformation-template.yaml \
       --stack-name fastapi-todo-app \
       --parameter-overrides Environment=production DatabasePassword=<your-password> \
       --capabilities CAPABILITY_IAM
   ```

## 📖 Usage Examples

### 1. User Registration
```bash
curl -X POST "http://localhost:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
         "username": "john_doe",
         "email": "john@example.com",
         "password": "securepassword123"
     }'
```

### 2. User Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
     -H "Content-Type: application/json" \
     -d '{
         "email": "john@example.com",
         "password": "securepassword123"
     }'
```

### 3. Create a Todo (Authenticated)
```bash
curl -X POST "http://localhost:8000/todos/" \
     -H "Authorization: Bearer <your-jwt-token>" \
     -H "Content-Type: application/json" \
     -d '{
         "title": "Learn FastAPI",
         "description": "Build a complete API with FastAPI",
         "priority": "high"
     }'
```

### 4. Get All Todos
```bash
curl -X GET "http://localhost:8000/todos/" \
     -H "Authorization: Bearer <your-jwt-token>"
```

## 🏗️ Project Structure

```
fastapi-todo-app/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── crud.py          # Database operations
│   ├── auth.py          # Authentication logic
│   └── database.py      # Database configuration
├── aws/
│   └── cloudformation-template.yaml  # AWS deployment template
├── scripts/
│   ├── deploy.sh        # AWS deployment script
│   └── dev-setup.sh     # Local development setup
├── docker-compose.yml   # Local development with Docker
├── Dockerfile          # Docker configuration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
└── README.md          # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:password@localhost:5432/todo_db` |
| `SECRET_KEY` | JWT secret key | `your-secret-key-change-this-in-production` |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT expiration time | `30` |
| `ENVIRONMENT` | Environment name | `development` |

### Database Migrations

This project uses SQLAlchemy with automatic table creation. For production use, consider using Alembic for database migrations:

```bash
# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head
```

## 🧪 Testing

To run tests locally:

```bash
# Start services
docker-compose up -d

# Run tests
docker-compose exec web python -m pytest

# Run tests with coverage
docker-compose exec web python -m pytest --cov=app
```

## 🚨 Security Considerations

- **Never use the default SECRET_KEY in production**
- **Use strong database passwords**
- **Enable HTTPS in production**
- **Use environment-specific configurations**
- **Implement rate limiting for production APIs**
- **Regularly update dependencies**

## 📊 Monitoring and Logging

The application includes:
- **Health checks** at the root endpoint (`/`)
- **Structured logging** with CloudWatch integration
- **Container health checks** in Docker configuration
- **Application Load Balancer health checks**

## 🔄 CI/CD Integration

For production deployments, consider setting up CI/CD pipelines with:
- **GitHub Actions** or **AWS CodePipeline**
- **Automated testing** before deployment
- **Blue/green deployments** for zero downtime
- **Infrastructure as Code** with CloudFormation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - Python SQL toolkit and ORM
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation using Python type hints
- [AWS](https://aws.amazon.com/) - Cloud infrastructure

## 📞 Support

For support, email support@example.com or create an issue in the repository.

---

**Built with ❤️ using FastAPI**
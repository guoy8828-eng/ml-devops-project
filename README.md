echo "# ML DevOps Project

A complete Machine Learning project with DevOps and MLOps practices.

## Project Overview

This project demonstrates:
- Machine Learning model development
- DevOps practices (CI/CD, Docker, Git workflows)
- MLOps practices (DVC, MLflow)

## Architecture

### Application
- FastAPI web service
- Machine Learning model inference
- Health checks and monitoring

### DevOps
- Git branching strategy (main <- staging <- dev <- feature/*)
- GitHub Actions CI/CD pipelines
- Docker containerization

### MLOps
- Data versioning with DVC
- Experiment tracking with MLflow
- Model registry and provenance

## Development Workflow

### Branching Strategy
\`\`\`
main (protected)    -> Production releases
staging (protected) -> Staging environment  
dev                 -> Development integration
feature/*           -> Feature development
\`\`\`

## Getting Started

### Local Development
\`\`\`bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest app/test_app.py

# Start development server
uvicorn app.main:app --reload
\`\`\`

### Docker Build
\`\`\`bash
docker build -t ml-devops-app .
docker run -p 8000:8000 ml-devops-app
\`\`\`" | Out-File -FilePath "README.md" -Encoding utf8
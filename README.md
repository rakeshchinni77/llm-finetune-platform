# LLM Fine-Tuning Platform

A production-style platform for **fine-tuning Large Language Models with dataset validation, asynchronous training, experiment tracking, and model registry**.

This system allows users to upload datasets, validate them, launch fine-tuning jobs, track metrics, and manage trained models through a REST API and web interface.

---

# Features

- Dataset upload and validation pipeline
- Duplicate detection and toxicity scanning
- Asynchronous model training using Celery workers
- Experiment tracking with Weights & Biases (W&B)
- Model artifact storage using MinIO (S3 compatible)
- Model registry for managing trained models
- REST API built with FastAPI
- Background job processing using Redis + Celery
- PostgreSQL for metadata storage
- Fully containerized with Docker
- CI pipeline with GitHub Actions (lint + tests + coverage)

---

# System Architecture

The platform follows a **microservice-style architecture** with separate components for API, background training workers, storage, and experiment tracking.

```
Frontend (React + Vite)
        |
        v
FastAPI Backend API
        |
        |--- PostgreSQL (metadata storage)
        |
        |--- Redis (task queue)
        |
        |--- Celery Worker (training jobs)
        |
        |--- MinIO (model artifacts storage)
        |
        |--- Weights & Biases (experiment tracking)
```

---

# Tech Stack

## Backend

- FastAPI
- SQLAlchemy
- Pydantic
- Celery
- Redis
- PostgreSQL

## Machine Learning

- HuggingFace Transformers
- PyTorch
- Detoxify (toxicity detection)
- Custom validation pipelines

## Storage

- MinIO (S3 compatible object storage)

## Frontend

- React
- Vite

## Infrastructure

- Docker
- Docker Compose
- GitHub Actions CI

---

#  Project Structure

```
llm-finetune-platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml                    # GitHub Actions CI pipeline
│
├── docker-compose.yml                # Multi-container orchestration
├── README.md                         # Project documentation
├── ARCHITECTURE.md                   # System architecture documentation
├── .env.example                      # Environment variable template
├── .gitignore                        # Git ignored files
├── pytest.ini                        # Pytest configuration (coverage + options)
│
├── frontend/                         # React + Vite frontend
│   │
│   ├── Dockerfile                    # Frontend container build
│   ├── package.json                  # Frontend dependencies
│   ├── package-lock.json
│   ├── vite.config.js
│   │
│   └── src/
│       ├── api/                      # API client functions
│       ├── components/               # UI components
│       ├── hooks/                    # Custom React hooks
│       ├── context/                  # Global state management
│       ├── pages/                    # Page-level components
│       └── App.jsx                   # Root application component
│
├── backend/                          # FastAPI backend
│   │
│   ├── Dockerfile                    # Backend container
│   ├── requirements.txt              # Python dependencies
│   ├── pyproject.toml
│   ├── alembic.ini                   # Alembic configuration
│   │
│   ├── app/
│   │   │
│   │   ├── main.py                   # FastAPI application entry point
│   │   │
│   │   ├── core/                     # Core infrastructure modules
│   │   │   ├── config.py             # Environment configuration
│   │   │   ├── database.py           # Database connection
│   │   │   ├── security.py           # JWT auth + password hashing
│   │   │   ├── logging.py            # Logging configuration
│   │   │   └── celery_app.py         # Celery configuration
│   │   │
│   │   ├── models/                   # SQLAlchemy models
│   │   │   ├── base.py
│   │   │   ├── user.py
│   │   │   ├── dataset.py
│   │   │   ├── job.py
│   │   │   └── model_registry.py
│   │   │
│   │   ├── schemas/                  # Pydantic schemas
│   │   │   ├── auth.py
│   │   │   ├── dataset.py
│   │   │   ├── job.py
│   │   │   ├── model_registry.py
│   │   │   └── user.py
│   │   │
│   │   ├── crud/                     # Database operations
│   │   │   ├── user_crud.py
│   │   │   ├── dataset_crud.py
│   │   │   ├── job_crud.py
│   │   │   └── model_registry_crud.py
│   │   │
│   │   ├── api/                      # API routes
│   │   │   ├── deps.py               # Dependency injection
│   │   │   │
│   │   │   └── v1/
│   │   │       ├── auth.py           # Authentication endpoints
│   │   │       ├── datasets.py       # Dataset endpoints
│   │   │       ├── jobs.py           # Training job endpoints
│   │   │       └── models.py         # Model registry endpoints
│   │   │
│   │   ├── services/                 # Business logic layer
│   │   │   ├── validation.py         # Dataset validation pipeline
│   │   │   ├── validation_report.py
│   │   │   ├── duplicate_detector.py
│   │   │   ├── toxicity_scan.py
│   │   │   ├── tokenizer.py
│   │   │   ├── s3_service.py         # MinIO object storage
│   │   │   └── wandb_service.py      # W&B experiment tracking
│   │   │
│   │   ├── tasks/                    # Background tasks
│   │   │   └── training_task.py      # Celery training job task
│   │   │
│   │   └── training/                 # Training pipeline
│   │       ├── trainer.py
│   │       ├── model_loader.py
│   │       ├── dataset_loader.py
│   │       ├── evaluator.py
│   │       └── artifact_manager.py
│   │
│   ├── alembic/                      # Database migrations
│   │
│   └── tests/                        # Automated tests
│       ├── test_auth.py
│       ├── test_datasets.py
│       ├── test_jobs.py
│       ├── test_jobs_extra.py
│       ├── test_jobs_extra2.py
│       ├── test_models.py
│       ├── test_security.py
│       ├── test_s3_service.py
│       ├── test_validation_pipeline.py
│       └── test_wandb_service.py
│
├── worker/                           # Celery worker container
│   │
│   ├── Dockerfile                    # Worker container build
│   └── requirements.txt              # Worker dependencies
│
└── scripts/
    ├── seed_db.py                    # Optional DB seeding script
    └── sample_dataset.jsonl          # Example dataset
```

---

# Local Setup

## 1️.Clone Repository

```bash
git clone https://github.com/rakeshchinni77/llm-finetune-platform.git
cd llm-finetune-platform
```

---

## 2️.Configure Environment Variables

Copy example file:

```bash
cp .env.example .env
```

Update variables if needed.

---

## 3️.Run the System

```bash
docker compose up --build
```

This will start:

- Backend API
- Frontend
- PostgreSQL
- Redis
- Celery worker
- MinIO object storage

---

# Access Services

| Service | URL |
|-------|------|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| MinIO Console | http://localhost:9001 |

---

# Example API Usage

## Register User

```
POST /auth/register
```

Example request:

```json
{
  "email": "user@example.com",
  "password": "securepassword"
}
```

---

## Login

```
POST /auth/login
```

Response:

```json
{
  "access_token": "JWT_TOKEN",
  "token_type": "bearer"
}
```

---

## Upload Dataset

```
POST /datasets/upload
```

Upload a JSONL dataset for training.

---

## Create Training Job

```
POST /jobs
```

Example request:

```json
{
  "dataset_id": 1,
  "model_name": "distilgpt2",
  "epochs": 3
}
```

---

## Check Job Status

```
GET /jobs/{job_id}
```

Example response:

```json
{
  "id": 1,
  "status": "completed",
  "model_id": 3
}
```

---

# Training Workflow

1️⃣ User uploads training dataset

2️⃣ Dataset validation pipeline runs

- JSONL parsing  
- instruction format validation  
- duplicate detection  
- toxicity scanning  

3️⃣ User creates a training job

4️⃣ Celery worker processes the job asynchronously

5️⃣ Training metrics logged to Weights & Biases

6️⃣ Model artifacts stored in MinIO

7️⃣ Model registered in the model registry

---

# Testing

Run backend tests:

```bash
cd backend
pytest
```

The project includes:

- API tests
- validation pipeline tests
- service tests
- security tests
- storage tests

Test coverage requirement:

```
>= 80%
```

---

# CI/CD Pipeline

GitHub Actions pipeline performs:

- Code checkout
- Python environment setup
- Dependency installation
- Linting with flake8
- Running pytest tests
- Coverage enforcement
- Docker image build verification

Pipeline runs on:

- push
- pull_request

---

# Docker Services

The system runs the following containers:

```
frontend
backend
worker
postgres
redis
minio
```

All services communicate through the Docker network.

---

# Security Features

- JWT authentication
- Password hashing with bcrypt
- Environment variable configuration
- Secure storage of model artifacts

---

# Future Improvements

- Distributed training support
- GPU training pipeline
- Model evaluation dashboard
- Kubernetes deployment
- Role-based access control

---

# Author

**Chinni Rakesh**  
B.Tech CSE (AI & ML)

---

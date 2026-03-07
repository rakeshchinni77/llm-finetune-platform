# System Architecture

This document explains the architecture of the **LLM Fine-Tuning Platform**, including its components, responsibilities, and how they interact to support dataset validation, asynchronous model training, experiment tracking, and artifact storage.

---

# 1. High-Level Architecture

The platform is built as a **distributed microservice-style system** where different services handle specific responsibilities.

```mermaid
graph TD

User[User / Browser]

User --> Frontend

Frontend --> BackendAPI

BackendAPI --> PostgreSQL
BackendAPI --> Redis
BackendAPI --> MinIO
BackendAPI --> W&B

BackendAPI --> CeleryQueue

CeleryQueue --> Worker

Worker --> TrainingPipeline

TrainingPipeline --> MinIO
TrainingPipeline --> W&B
TrainingPipeline --> PostgreSQL
```

---

# 2. Core Components

The platform consists of the following major services.

## Frontend (React + Vite)

Responsibilities:

* Provides the web user interface.
* Allows users to:

  * Register and login
  * Upload datasets
  * Configure training jobs
  * Monitor job progress
* Communicates with the backend using REST APIs.

Technologies:

* React
* Vite
* Axios (API requests)

---

## Backend API (FastAPI)

The backend API is the central control layer of the platform.

Responsibilities:

* User authentication and authorization
* Dataset upload and validation
* Training job creation
* Job lifecycle management
* Model registry management
* Communication with background workers
* Logging and experiment tracking integration

Technologies:

* FastAPI
* SQLAlchemy
* Pydantic
* JWT Authentication

Key API modules:

```
auth.py
datasets.py
jobs.py
models.py
```

---

## PostgreSQL Database

PostgreSQL is used as the **primary metadata storage**.

Stored data includes:

* Users
* Uploaded datasets
* Training jobs
* Model registry entries
* Job status updates

Benefits:

* ACID compliant
* reliable structured data storage
* strong relational modeling

---

## Redis

Redis serves two purposes:

1. **Celery message broker**
2. **task queue management**

Responsibilities:

* Stores pending training jobs
* Enables asynchronous job processing
* Coordinates workers

---

## Celery Worker

Celery workers execute long-running training jobs asynchronously.

Responsibilities:

* Retrieve training jobs from Redis queue
* Execute model training pipeline
* Update job status
* Log metrics
* Upload artifacts

Advantages:

* Non-blocking API requests
* scalable job processing
* distributed worker support

---

## Training Pipeline

The training pipeline performs the core machine learning tasks.

Key modules:

```
trainer.py
model_loader.py
dataset_loader.py
evaluator.py
artifact_manager.py
```

Responsibilities:

* Load pre-trained language model
* Prepare dataset
* Run fine-tuning process
* Evaluate training performance
* Save trained model artifacts

Frameworks used:

* PyTorch
* HuggingFace Transformers

---

## Dataset Validation Pipeline

Before training begins, datasets pass through validation checks.

Validation stages:

1. JSONL structure validation
2. Instruction formatting verification
3. Duplicate detection
4. Toxicity detection
5. Tokenization validation

This ensures:

* clean training data
* safe model behavior
* consistent training format

---

## MinIO Object Storage

MinIO provides **S3-compatible object storage** for model artifacts.

Stored artifacts:

* trained model weights
* tokenizer files
* checkpoints
* training outputs

Benefits:

* scalable storage
* S3 compatibility
* container-friendly deployment

---

## Weights & Biases (W&B)

W&B is used for **experiment tracking and monitoring**.

Tracked metrics:

* training loss
* validation loss
* learning rate
* epoch metrics
* experiment configuration

This enables:

* experiment reproducibility
* training monitoring
* model comparison

---

# 3. Training Job Lifecycle

The lifecycle of a training job follows these stages.

```mermaid
graph TD

UserUpload[User uploads dataset]
UserUpload --> DatasetValidation

DatasetValidation --> CreateJob

CreateJob --> QueueJob

QueueJob --> RedisQueue

RedisQueue --> Worker

Worker --> ModelTraining

ModelTraining --> LogMetrics

LogMetrics --> SaveArtifacts

SaveArtifacts --> UpdateJobStatus

UpdateJobStatus --> Completed
```

Stages:

1. Dataset uploaded
2. Dataset validation pipeline runs
3. Training job created
4. Job added to Redis queue
5. Celery worker processes job
6. Model training executes
7. Metrics logged to W&B
8. Artifacts stored in MinIO
9. Job marked completed

---

# 4. API Request Flow

The typical request flow in the system is:

```
User → Frontend → Backend API → Database
                         ↓
                     Redis Queue
                         ↓
                    Celery Worker
                         ↓
                Training Pipeline
                         ↓
               MinIO + W&B Tracking
```

---

# 5. Dockerized Deployment

The platform is fully containerized using Docker.

Services defined in `docker-compose.yml`:

```
frontend
backend
worker
postgres
redis
minio
minio-init
```

Advantages:

* reproducible development environment
* simplified deployment
* service isolation
* consistent infrastructure

---

# 6. CI/CD Pipeline

GitHub Actions pipeline performs automated checks on each commit.

Steps include:

1. Install backend dependencies
2. Run linting with flake8
3. Execute pytest test suite
4. Enforce test coverage ≥ 80%
5. Build Docker images

This ensures code quality and platform reliability.

---

# 7. Security Considerations

Security measures implemented:

* JWT-based authentication
* Password hashing with bcrypt
* Environment variable configuration
* Input validation on dataset uploads
* Secure object storage access

---

# 8. Scalability Considerations

The architecture supports scaling by:

* adding multiple Celery workers
* using distributed Redis queues
* deploying backend replicas behind load balancers
* storing artifacts in scalable object storage

This design allows the platform to handle multiple concurrent fine-tuning jobs.

---

# 9. Summary

The LLM Fine-Tuning Platform integrates:

* modern API design (FastAPI)
* asynchronous job execution (Celery + Redis)
* scalable storage (MinIO)
* experiment tracking (W&B)
* containerized infrastructure (Docker)

This architecture enables reliable, scalable, and production-style fine-tuning workflows for large language models.

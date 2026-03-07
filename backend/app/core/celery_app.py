from celery import Celery
import os

# -----------------------------
# Redis Configuration
# -----------------------------
CELERY_BROKER_URL = os.getenv(
    "CELERY_BROKER_URL",
    "redis://localhost:6379/0"
)

CELERY_RESULT_BACKEND = os.getenv(
    "CELERY_RESULT_BACKEND",
    "redis://localhost:6379/0"
)

# -----------------------------
# Create Celery Application
# -----------------------------
celery_app = Celery(
    "llm_finetune_platform",
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
)

# -----------------------------
# Celery Configuration
# -----------------------------
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

# -----------------------------
# IMPORTANT — Register Tasks
# -----------------------------
import app.tasks.training_task
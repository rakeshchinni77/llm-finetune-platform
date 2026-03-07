from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import setup_logging, get_logger
from app.core.database import engine
from app.models.base import Base
import app.models  # ensures all models are registered

from app.api.v1.auth import router as auth_router
from app.api.v1.datasets import router as datasets_router
from app.api.v1.jobs import router as jobs_router
from app.api.v1.models import router as models_router


# Logging Setup

setup_logging()
logger = get_logger(__name__)


# FastAPI App Initialization

app = FastAPI(
    title="LLM Fine-Tuning Platform API",
    description="Self-Service LLM Fine-Tuning Platform",
    version="1.0.0",
)


# CORS Configuration

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # React frontend
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Router Registration

app.include_router(auth_router)
app.include_router(datasets_router)
app.include_router(jobs_router)
app.include_router(models_router)


# Startup Events

@app.on_event("startup")
def startup_event():
    """
    Runs when the application starts.
    """

    logger.info("Starting LLM Fine-Tuning Platform API")
    logger.info(f"Environment: {settings.APP_ENV}")

    # Temporary DB table creation (Alembic manages schema in production)
    Base.metadata.create_all(bind=engine)

    logger.info("Database tables ensured")


# Health Check

@app.get("/")
def root():
    """
    Basic health check endpoint.
    """

    return {
        "message": "LLM Fine-Tuning Platform API",
        "environment": settings.APP_ENV,
        "status": "running",
    }
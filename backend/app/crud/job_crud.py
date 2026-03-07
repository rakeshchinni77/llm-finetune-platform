from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.models.job import Job


def create_job(
    db: Session,
    user_id: int,
    dataset_id: int,
    status: str = "queued",
) -> Job:
    """
    Create a new training job.
    """

    job = Job(
        user_id=user_id,
        dataset_id=dataset_id,
        status=status,
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


def get_jobs_by_user(
    db: Session,
    user_id: int,
) -> List[Job]:
    """
    Get all jobs for a specific user.
    """

    return (
        db.query(Job)
        .filter(Job.user_id == user_id)
        .order_by(Job.created_at.desc())
        .all()
    )


def get_job(
    db: Session,
    job_id: int,
) -> Optional[Job]:
    """
    Retrieve a job by ID.
    """

    return (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )


def update_job_status(
    db: Session,
    job_id: int,
    status: str,
    error_message: Optional[str] = None,
) -> Optional[Job]:
    """
    Update job status during lifecycle.
    """

    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return None

    job.status = status

    # Track lifecycle timestamps
    if status == "running":
        job.started_at = datetime.utcnow()

    if status in ["completed", "failed"]:
        job.completed_at = datetime.utcnow()

    # Save error message if present
    if error_message:
        job.error_message = error_message

    db.commit()
    db.refresh(job)

    return job


def delete_job(
    db: Session,
    job_id: int,
) -> bool:
    """
    Delete a job.
    """

    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return False

    db.delete(job)
    db.commit()

    return True
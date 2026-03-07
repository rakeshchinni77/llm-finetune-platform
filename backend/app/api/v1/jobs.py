from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user

from app.schemas.job import JobCreate, JobResponse, JobList

from app.crud.job_crud import (
    create_job,
    get_jobs_by_user,
    get_job,
    delete_job,
)

from app.tasks.training_task import run_training_job


router = APIRouter(prefix="/jobs", tags=["Jobs"])


# -----------------------------
# Create Job
# -----------------------------
@router.post("", response_model=JobResponse)
def create_training_job(
    job_data: JobCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Create a new training job and send task to Celery.
    """

    job = create_job(
        db=db,
        user_id=current_user.id,
        dataset_id=job_data.dataset_id,
        status="queued",
    )

    # Send task to Celery
    run_training_job.delay(job.id)

    return job


# -----------------------------
# List Jobs
# -----------------------------
@router.get("", response_model=list[JobList])
def list_jobs(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    jobs = get_jobs_by_user(db, current_user.id)

    return jobs


# -----------------------------
# Get Job
# -----------------------------
@router.get("/{job_id}", response_model=JobResponse)
def get_job_by_id(
    job_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    job = get_job(db, job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


# -----------------------------
# Delete Job
# -----------------------------
@router.delete("/{job_id}")
def delete_job_by_id(
    job_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    success = delete_job(db, job_id)

    if not success:
        raise HTTPException(status_code=404, detail="Job not found")

    return {"message": "Job deleted"}
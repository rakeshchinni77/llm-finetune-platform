from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
import io

from app.core.database import get_db
from app.api.deps import get_current_user

from app.services.s3_service import S3Service
from app.services.validation import DatasetValidator

from app.crud.dataset_crud import (
    create_dataset,
    get_datasets_by_user,
    get_dataset,
    delete_dataset,
)

from app.schemas.dataset import DatasetResponse, DatasetList


router = APIRouter(prefix="/datasets", tags=["Datasets"])

s3 = S3Service()
validator = DatasetValidator()


# Upload Dataset
@router.post("/datasets/upload", response_model=DatasetResponse)
def upload_dataset(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Upload dataset and run validation pipeline.
    """

    if not file.filename.endswith(".jsonl"):
        raise HTTPException(
            status_code=400,
            detail="Dataset must be JSONL format",
        )

    # Read file once
    file_bytes = file.file.read()

    # Upload dataset to MinIO
    object_key = s3.upload_dataset(
        file_obj=io.BytesIO(file_bytes),
        filename=file.filename,
        user_id=current_user.id,
    )

    # Save dataset metadata
    dataset = create_dataset(
        db=db,
        user_id=current_user.id,
        name=file.filename,
        file_path=object_key,
        num_rows=0,
        status="processing",
    )

    db.commit()
    db.refresh(dataset)

    # Run validation pipeline
    validation_result = validator.validate_dataset(
        file_obj=io.BytesIO(file_bytes),
        dataset_id=dataset.id,
        user_id=current_user.id,
    )

    num_rows = validation_result["total_rows"]
    report_path = validation_result["report_path"]

    # Update dataset after validation
    dataset.num_rows = num_rows
    dataset.status = "validated"
    dataset.validation_report_path = report_path

    db.commit()
    db.refresh(dataset)

    return dataset


# List User Datasets
@router.get("", response_model=list[DatasetList])
def list_datasets(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    datasets = get_datasets_by_user(db, user_id=current_user.id)

    return datasets


# Get Dataset
@router.get("/{dataset_id}", response_model=DatasetResponse)
def get_dataset_by_id(
    dataset_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    dataset = get_dataset(db, dataset_id)

    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")

    return dataset


# Delete Dataset
@router.delete("/{dataset_id}")
def delete_dataset_by_id(
    dataset_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    dataset = get_dataset(db, dataset_id)

    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")

    delete_dataset(db, dataset_id)

    return {"message": "Dataset deleted"}
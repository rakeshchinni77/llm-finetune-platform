from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.api.deps import get_current_user

from app.crud.model_registry_crud import (
    get_models,
    get_model,
    delete_model,
)

from app.schemas.model_registry import (
    ModelResponse,
    ModelList,
)

router = APIRouter(
    prefix="/models",
    tags=["Models"],
)


# -----------------------------
# List Models
# -----------------------------
@router.get("", response_model=List[ModelList])
def list_models(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    List all registered models in the model registry.
    """

    models = get_models(db)

    return models


# -----------------------------
# Get Model Details
# -----------------------------
@router.get("/{model_id}", response_model=ModelResponse)
def get_model_by_id(
    model_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Retrieve details of a specific model.
    """

    model = get_model(db, model_id)

    if not model:
        raise HTTPException(
            status_code=404,
            detail="Model not found",
        )

    return model


# -----------------------------
# Delete Model
# -----------------------------
@router.delete("/{model_id}")
def delete_model_by_id(
    model_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Delete model metadata from the registry.
    """

    deleted = delete_model(db, model_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Model not found",
        )

    return {"message": "Model deleted successfully"}
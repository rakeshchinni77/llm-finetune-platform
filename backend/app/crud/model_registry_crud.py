from sqlalchemy.orm import Session
from typing import List, Optional

from app.models.model_registry import ModelRegistry


def create_model(
    db: Session,
    job_id: int,
    dataset_id: int,
    base_model: str,
    artifact_path: str,
    metrics: dict = None,
    hyperparameters: dict = None,
) -> ModelRegistry:
    """
    Create a new model registry entry.
    """

    model = ModelRegistry(
        job_id=job_id,
        dataset_id=dataset_id,
        base_model=base_model,
        artifact_path=artifact_path,
        metrics=metrics,
        hyperparameters=hyperparameters,
    )

    db.add(model)
    db.commit()
    db.refresh(model)

    return model


def get_model(
    db: Session,
    model_id: int,
) -> Optional[ModelRegistry]:
    """
    Retrieve a model by ID.
    """

    return (
        db.query(ModelRegistry)
        .filter(ModelRegistry.id == model_id)
        .first()
    )


def get_models(
    db: Session,
) -> List[ModelRegistry]:
    """
    Retrieve all models.
    """

    return (
        db.query(ModelRegistry)
        .order_by(ModelRegistry.created_at.desc())
        .all()
    )


def delete_model(
    db: Session,
    model_id: int,
) -> bool:
    """
    Delete a model entry.
    """

    model = (
        db.query(ModelRegistry)
        .filter(ModelRegistry.id == model_id)
        .first()
    )

    if not model:
        return False

    db.delete(model)
    db.commit()

    return True
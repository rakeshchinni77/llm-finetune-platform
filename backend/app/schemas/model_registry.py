from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime


class ModelBase(BaseModel):
    """
    Base model schema.
    """

    job_id: int
    dataset_id: int
    base_model: str


class ModelCreate(ModelBase):
    """
    Schema used when registering a new model.
    """

    artifact_path: str
    metrics: Optional[Dict] = None
    hyperparameters: Optional[Dict] = None


class ModelResponse(ModelBase):
    """
    Schema returned in API responses.
    """

    id: int
    artifact_path: str
    metrics: Optional[Dict] = None
    hyperparameters: Optional[Dict] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ModelList(BaseModel):
    """
    Lightweight model schema for listing models.
    """

    id: int
    base_model: str
    dataset_id: int
    created_at: datetime

    class Config:
        from_attributes = True
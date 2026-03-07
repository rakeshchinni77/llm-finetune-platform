from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class JobCreate(BaseModel):
    dataset_id: int


class JobResponse(BaseModel):
    id: int
    user_id: int
    dataset_id: int
    status: str

    error_message: Optional[str] = None

    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class JobList(BaseModel):
    id: int
    dataset_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
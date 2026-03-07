from datetime import datetime
from pydantic import BaseModel, Field


class DatasetCreate(BaseModel):
    """
    Schema used when creating a dataset record.
    """

    name: str = Field(..., example="translation_dataset")
    file_path: str = Field(..., example="datasets/user_1/translation_dataset.jsonl")
    num_rows: int | None = Field(None, example=1200)


class DatasetResponse(BaseModel):
    """
    Schema returned when a dataset is fetched.
    """

    id: int
    user_id: int
    name: str
    file_path: str
    num_rows: int | None
    status: str
    uploaded_at: datetime

    class Config:
        from_attributes = True


class DatasetList(BaseModel):
    """
    Schema for listing multiple datasets.
    """

    datasets: list[DatasetResponse]
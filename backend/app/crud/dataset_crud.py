from sqlalchemy.orm import Session
from typing import List, Optional

from app.models.dataset import Dataset


def create_dataset(
    db: Session,
    user_id: int,
    name: str,
    file_path: str,
    num_rows: Optional[int] = None,
    status: str = "uploaded",
) -> Dataset:
    """
    Create a dataset record in the database.
    """

    dataset = Dataset(
        user_id=user_id,
        name=name,
        file_path=file_path,
        num_rows=num_rows,
        status=status,
    )

    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    return dataset


def get_datasets_by_user(
    db: Session,
    user_id: int,
) -> List[Dataset]:
    """
    Fetch all datasets belonging to a specific user.
    """

    return (
        db.query(Dataset)
        .filter(Dataset.user_id == user_id)
        .order_by(Dataset.uploaded_at.desc())
        .all()
    )


def get_dataset(
    db: Session,
    dataset_id: int,
) -> Optional[Dataset]:
    """
    Retrieve a dataset by its ID.
    """

    return (
        db.query(Dataset)
        .filter(Dataset.id == dataset_id)
        .first()
    )


def delete_dataset(
    db: Session,
    dataset_id: int,
) -> bool:
    """
    Delete a dataset record.
    """

    dataset = (
        db.query(Dataset)
        .filter(Dataset.id == dataset_id)
        .first()
    )

    if not dataset:
        return False

    db.delete(dataset)
    db.commit()

    return True
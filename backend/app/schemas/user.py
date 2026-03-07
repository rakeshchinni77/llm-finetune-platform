from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    """
    Schema used when creating a new user.
    """

    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """
    Schema returned when sending user data to the client.
    """

    id: int
    email: EmailStr
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
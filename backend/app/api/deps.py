from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token
from app.crud.user_crud import get_user_by_email
from app.models.user import User


def get_current_user(
    payload: dict = Depends(decode_access_token),
    db: Session = Depends(get_db),
) -> User:
    """
    Retrieve the currently authenticated user from JWT token.
    """

    email = payload.get("sub")

    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

    user = get_user_by_email(db, email=email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )

    return user
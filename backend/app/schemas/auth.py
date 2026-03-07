from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    """
    Schema for login request.
    """

    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """
    Schema returned after successful authentication.
    """

    access_token: str
    token_type: str = "bearer"
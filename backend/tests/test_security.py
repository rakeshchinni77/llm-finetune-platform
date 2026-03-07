from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
)


def test_password_hash_and_verify():
    """
    Test hashing and verifying passwords.
    """
    password = "securepassword123"

    hashed = hash_password(password)

    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("wrongpassword", hashed) is False


def test_create_access_token():
    """
    Test JWT creation.
    """
    token = create_access_token(subject="test@example.com")

    assert isinstance(token, str)
    assert len(token) > 20


def test_decode_access_token():
    """
    Test JWT decoding.
    """
    token = create_access_token(subject="user@example.com")

    payload = decode_access_token(token)

    assert payload["sub"] == "user@example.com"
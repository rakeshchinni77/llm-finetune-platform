import pytest
from fastapi.testclient import TestClient
from faker import Faker

from app.main import app
from app.core.database import Base, engine
from sqlalchemy.orm import sessionmaker


# -----------------------------
# Test Database Setup
# -----------------------------

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """
    Create tables before tests run.
    """

    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


# -----------------------------
# Test Client
# -----------------------------

@pytest.fixture
def client():
    """
    FastAPI test client.
    """

    with TestClient(app) as c:
        yield c


# -----------------------------
# Faker Fixture
# -----------------------------

@pytest.fixture
def faker():
    """
    Fake data generator.
    """

    return Faker()


# -----------------------------
# Create Test User
# -----------------------------

@pytest.fixture
def test_user(client, faker):
    """
    Register a user for testing.
    """

    email = faker.email()
    password = "testpassword123"

    client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password
        }
    )

    return {
        "email": email,
        "password": password
    }


# -----------------------------
# Auth Token Fixture
# -----------------------------

@pytest.fixture
def auth_token(client, test_user):
    """
    Login and return JWT token.
    """

    response = client.post(
        "/auth/login",
        data={
            "username": test_user["email"],
            "password": test_user["password"]
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        }
    )

    token = response.json()["access_token"]

    return token


# -----------------------------
# Auth Headers
# -----------------------------

@pytest.fixture
def auth_headers(auth_token):
    """
    Authorization headers for authenticated requests.
    """

    return {
        "Authorization": f"Bearer {auth_token}"
    }
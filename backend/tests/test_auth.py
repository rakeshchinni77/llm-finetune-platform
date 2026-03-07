def test_register_user(client, faker):
    """
    Test user registration endpoint.
    """

    email = faker.email()
    password = "testpassword123"

    response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == email


def test_login_user(client, faker):
    """
    Test login endpoint.
    """

    email = faker.email()
    password = "testpassword123"

    # Register user first
    client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password
        }
    )

    # Login
    response = client.post(
        "/auth/login",
        data={
            "username": email,
            "password": password
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"
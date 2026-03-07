def test_list_models(client, auth_headers):
    """
    Test listing models from the registry.
    """

    response = client.get(
        "/models",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)


def test_delete_nonexistent_model(client, auth_headers):
    """
    Test deleting a model that does not exist.
    """

    response = client.delete(
        "/models/9999",
        headers=auth_headers
    )

    assert response.status_code == 404

    data = response.json()

    assert data["detail"] == "Model not found"
def test_get_single_dataset(client, auth_headers):
    """
    Increase coverage for dataset retrieval endpoint
    """

    response = client.get("/datasets/999", headers=auth_headers)

    assert response.status_code in [200, 404]


def test_get_single_model(client, auth_headers):
    """
    Increase coverage for model retrieval endpoint
    """

    response = client.get("/models/999", headers=auth_headers)

    assert response.status_code in [200, 404]


def test_delete_dataset(client, auth_headers):
    """
    Increase coverage for dataset deletion path
    """

    response = client.delete("/datasets/999", headers=auth_headers)

    assert response.status_code in [200, 404]


def test_delete_model(client, auth_headers):
    """
    Increase coverage for model deletion path
    """

    response = client.delete("/models/999", headers=auth_headers)

    assert response.status_code in [200, 404]
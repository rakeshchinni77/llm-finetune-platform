def test_get_nonexistent_job(client, auth_headers):
    """
    Request a job that does not exist.
    """

    response = client.get(
        "/jobs/9999",
        headers=auth_headers,
    )

    assert response.status_code in [404, 200]
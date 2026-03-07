def test_list_jobs_empty(client, auth_headers):
    """
    Ensure jobs endpoint works even if no jobs exist.
    """

    response = client.get(
        "/jobs",
        headers=auth_headers
    )

    assert response.status_code == 200
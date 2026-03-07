import io


def test_upload_dataset(client, auth_headers):
    """
    Test dataset upload endpoint.
    """

    dataset_content = """{"instruction":"Say hello","input":"","output":"Hello"}
{"instruction":"Say bye","input":"","output":"Goodbye"}
"""

    file = io.BytesIO(dataset_content.encode("utf-8"))

    response = client.post(
        "/datasets/datasets/upload",
        headers=auth_headers,
        files={"file": ("sample.jsonl", file, "application/json")}
    )

    assert response.status_code == 200

    data = response.json()

    assert "id" in data
    assert data["name"] == "sample.jsonl"


def test_list_datasets(client, auth_headers):
    """
    Test dataset listing endpoint.
    """

    response = client.get(
        "/datasets",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
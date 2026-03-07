import io
from app.api.v1 import datasets


def create_test_dataset(client, auth_headers):
    """
    Helper to upload dataset before creating job.
    Reset validator state to avoid LSH duplicate keys.
    """

    # Reset validator between tests
    datasets.validator = datasets.DatasetValidator()

    dataset_content = """{"instruction":"Say hello","input":"","output":"Hello"}
{"instruction":"Say bye","input":"","output":"Goodbye"}
"""

    file = io.BytesIO(dataset_content.encode("utf-8"))

    response = client.post(
        "/datasets/datasets/upload",
        headers=auth_headers,
        files={"file": ("sample.jsonl", file, "application/json")},
    )

    assert response.status_code == 200

    return response.json()["id"]


def test_create_training_job(client, auth_headers):
    """
    Test creating training job.
    """

    dataset_id = create_test_dataset(client, auth_headers)

    response = client.post(
        "/jobs",
        headers=auth_headers,
        json={
            "dataset_id": dataset_id
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "id" in data
    assert data["dataset_id"] == dataset_id


def test_list_jobs(client, auth_headers):
    """
    Test listing jobs.
    """

    response = client.get(
        "/jobs",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
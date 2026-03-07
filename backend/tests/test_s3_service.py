import pytest
from unittest.mock import MagicMock

from app.services.s3_service import S3Service


def test_generate_object_key():
    """
    Ensure object key format is correct.
    """

    s3 = S3Service()

    key = s3.generate_object_key(
        user_id=1,
        filename="dataset.jsonl"
    )

    assert key.startswith("datasets/user_1/")
    assert key.endswith("_dataset.jsonl")


def test_upload_bytes():
    """
    Test upload_bytes using mocked S3 client.
    """

    s3 = S3Service()

    # mock boto3 client
    s3.client = MagicMock()

    data = b"sample data"
    object_key = "datasets/test/file.txt"

    s3.upload_bytes(
        data=data,
        object_key=object_key,
        content_type="text/plain"
    )

    # ensure upload_fileobj was called
    assert s3.client.upload_fileobj.called
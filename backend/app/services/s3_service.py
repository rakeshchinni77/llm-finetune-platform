import uuid
from typing import BinaryIO

import boto3
from botocore.client import Config

from app.core.config import settings


class S3Service:
    """
    Service for interacting with S3-compatible object storage (MinIO).
    """

    def __init__(self):
        self.client = boto3.client(
            "s3",
            endpoint_url=settings.S3_ENDPOINT,
            aws_access_key_id=settings.S3_ACCESS_KEY,
            aws_secret_access_key=settings.S3_SECRET_KEY,
            config=Config(signature_version="s3v4"),
            region_name="us-east-1",
        )

        self.bucket = settings.S3_BUCKET

    def generate_object_key(
        self,
        user_id: int,
        filename: str,
    ) -> str:
        """
        Generate unique object key for uploaded dataset.
        """

        unique_id = uuid.uuid4().hex

        return f"datasets/user_{user_id}/{unique_id}_{filename}"

    def upload_dataset(
        self,
        file_obj: BinaryIO,
        user_id: int,
        filename: str,
    ) -> str:
        """
        Upload dataset file to S3 / MinIO.
        """

        object_key = self.generate_object_key(user_id, filename)

        self.client.upload_fileobj(
            Fileobj=file_obj,
            Bucket=self.bucket,
            Key=object_key,
        )

        return object_key

    def get_file_url(
        self,
        object_key: str,
    ) -> str:
        """
        Generate file URL.
        """

        return f"{settings.S3_ENDPOINT}/{self.bucket}/{object_key}"
    def upload_bytes(
        self,
        data: bytes,
        object_key: str,
        content_type: str = "application/octet-stream",
    ):
        """
        Upload raw bytes to MinIO.
        """
        import io

        file_obj = io.BytesIO(data)
        
        self.client.upload_fileobj(
            Fileobj=file_obj,
            Bucket=self.bucket,
            Key=object_key,
            ExtraArgs={"ContentType": content_type},
        )
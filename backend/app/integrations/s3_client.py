import boto3
from botocore.config import Config
from typing import Optional, BinaryIO
import uuid
import os

from ..core.config import settings


class S3Client:
    def __init__(self):
        self.client = boto3.client(
            "s3",
            region_name=settings.AWS_REGION,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
        )
        self.bucket = settings.S3_BUCKET_NAME

    def upload_file(
        self,
        file: BinaryIO,
        filename: str,
        project_id: str,
        content_type: str = "application/octet-stream",
    ) -> str:
        """Upload a file to S3 and return the key."""
        ext = os.path.splitext(filename)[1]
        key = f"projects/{project_id}/{uuid.uuid4()}{ext}"

        self.client.upload_fileobj(
            file, self.bucket, key, ExtraArgs={"ContentType": content_type}
        )

        return key

    def download_file(self, key: str) -> bytes:
        """Download a file from S3."""
        response = self.client.get_object(Bucket=self.bucket, Key=key)
        return response["Body"].read()

    def delete_file(self, key: str) -> None:
        """Delete a file from S3."""
        self.client.delete_object(Bucket=self.bucket, Key=key)

    def get_presigned_url(self, key: str, expires_in: int = 3600) -> str:
        """Generate a presigned URL for downloading a file."""
        return self.client.generate_presigned_url(
            "get_object",
            Params={"Bucket": self.bucket, "Key": key},
            ExpiresIn=expires_in,
        )

    def list_files(self, prefix: str) -> list:
        """List files with a given prefix."""
        response = self.client.list_objects_v2(Bucket=self.bucket, Prefix=prefix)
        return response.get("Contents", [])


s3_client = S3Client()

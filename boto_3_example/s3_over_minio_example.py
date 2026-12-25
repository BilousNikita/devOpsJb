
# By Docker 
# running docker desktop 
# docker volume create minio-data
# docker run -d --name minio -p 127.0.0.1:9000:9000 -p 127.0.0.1:9001:9001 -e MINIO_ROOT_USER=admin -e MINIO_ROOT_PASSWORD=DemoPassword123 -v minio-data:/data sourcemation/minio:latest server /data --console-address ":9001"
# docker start minio
# the docker will open at 127.0.0.1:9001


import os
from typing import Any

import boto3
from botocore.client import Config


MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "http://127.0.0.1:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ROOT_USER", "admin")
MINIO_SECRET_KEY = os.getenv("MINIO_ROOT_PASSWORD", "DemoPassword123")

BUCKET_NAME = "demo-bucket4"
OBJECT_KEY = "hello1.txt"


def create_s3_client() -> Any:
    """Create a boto3 S3 client configured for MinIO."""
    return boto3.client(
        "s3",
        endpoint_url=MINIO_ENDPOINT,
        aws_access_key_id=MINIO_ACCESS_KEY,
        aws_secret_access_key=MINIO_SECRET_KEY,
        region_name="us-east-1",
        config=Config(signature_version="s3v4"),
    )


def ensure_bucket(s3: Any) -> None:
    """Create the demo bucket when it does not already exist."""
    bucket_names = [bucket["Name"] for bucket in s3.list_buckets().get("Buckets", [])]
    if BUCKET_NAME not in bucket_names:
        s3.create_bucket(Bucket=BUCKET_NAME)
        print(f"&& Created bucket: {BUCKET_NAME}")


def main() -> None:
    """Upload, list, and retrieve the demo object from MinIO."""
    s3 = create_s3_client()
    ensure_bucket(s3)

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=OBJECT_KEY,
        Body=b"Hello MinIO from boto4\n",
    )

    objects = s3.list_objects_v2(Bucket=BUCKET_NAME).get("Contents", [])
    print(f"&& Objects: {[item['Key'] for item in objects]}")

    data = s3.get_object(Bucket=BUCKET_NAME, Key=OBJECT_KEY)["Body"].read()
    print(f"&& Content: {data.decode('utf-8').strip()}")


if __name__ == "__main__":
    main()
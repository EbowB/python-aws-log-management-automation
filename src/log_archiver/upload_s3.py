
import hashlib
from pathlib import Path

import boto3


def calculate_sha256(file_path: Path) -> str:
    """Calculate a file's SHA-256 checksum in chunks."""
    digest = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def upload_archive(
    archive_path: Path,
    bucket: str,
    prefix: str,
    region: str,
) -> dict:
    """Upload an archive and verify its size and checksum metadata."""

    archive_path = Path(archive_path)

    if not archive_path.is_file():
        raise FileNotFoundError(archive_path)

    s3 = boto3.client("s3", region_name=region)
    key = f"{prefix.rstrip('/')}/{archive_path.name}"
    checksum = calculate_sha256(archive_path)

    s3.upload_file(
        str(archive_path),
        bucket,
        key,
        ExtraArgs={"Metadata": {"sha256": checksum}},
    )

    response = s3.head_object(Bucket=bucket, Key=key)

    if response.get("Metadata", {}).get("sha256") != checksum:
        raise RuntimeError(f"S3 checksum verification failed: {key}")

    if response["ContentLength"] != archive_path.stat().st_size:
        raise RuntimeError(f"S3 size verification failed: {key}")

    return {
        "bucket": bucket,
        "key": key,
        "size": response["ContentLength"],
        "sha256": checksum,
    }

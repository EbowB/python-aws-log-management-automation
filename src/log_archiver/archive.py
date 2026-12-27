
import logging
from pathlib import Path

from .compress import discover_logs, compress_log
from .upload_s3 import upload_archive

logger = logging.getLogger(__name__)


def archive_logs(config: dict) -> None:
    """Compress, upload, verify, and safely remove original logs."""

    log_config = config["logs"]
    aws_config = config["aws"]
    archive_config = config["archive"]

    log_directory = log_config["directory"]
    bucket = aws_config["bucket"]
    prefix = aws_config["prefix"]
    region = aws_config["region"]

    patterns = log_config.get("patterns", ["syslog.[0-9]*"])

    processed = 0
    failed = 0

    for pattern in patterns:
        logs = discover_logs(log_directory, pattern)

        for source in logs:
            try:
                logger.info("Processing %s", source)

                original_size = source.stat().st_size
                compressed = compress_log(source)

                result = upload_archive(
                    compressed,
                    bucket,
                    prefix,
                    region,
                )

                if archive_config.get("delete_local_after_upload", False):
                    source.unlink()

                compressed_size = compressed.stat().st_size
                savings = (
                    (1 - compressed_size / original_size) * 100
                    if original_size else 0
                )

                logger.info(
                    "Archived %s | S3: s3://%s/%s | "
                    "Original: %d bytes | Compressed: %d bytes | "
                    "Savings: %.1f%%",
                    source.name,
                    result["bucket"],
                    result["key"],
                    original_size,
                    compressed_size,
                    savings,
                )

                processed += 1

            except Exception:
                failed += 1
                logger.exception("Failed to archive %s", source)

    logger.info(
        "Archival run completed: %d successful, %d failed",
        processed,
        failed,
    )

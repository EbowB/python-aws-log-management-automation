
import gzip
import shutil
from pathlib import Path


def discover_logs(directory: str, pattern: str = "syslog.[0-9]*") -> list[Path]:
    """Find uncompressed rotated syslog files."""
    log_dir = Path(directory)

    if not log_dir.is_dir():
        raise NotADirectoryError(f"Log directory not found: {directory}")

    return sorted(
        path
        for path in log_dir.glob(pattern)
        if path.is_file()
        and not path.is_symlink()
        and not path.name.endswith(".gz")
    )


def compress_log(source: Path) -> Path:
    """Compress a log file and verify the resulting gzip archive."""
    source = Path(source)
    destination = source.with_name(source.name + ".gz")
    temporary = destination.with_name(destination.name + ".tmp")

    if not source.is_file() or source.is_symlink():
        raise ValueError(f"Invalid source log file: {source}")

    if destination.exists():
        raise FileExistsError(f"Archive already exists: {destination}")

    if temporary.exists():
        raise FileExistsError(f"Temporary archive already exists: {temporary}")

    try:
        with source.open("rb") as original:
            with gzip.open(temporary, "wb") as archive:
                shutil.copyfileobj(original, archive)

        # Verify the compressed archive can be fully decompressed.
        with gzip.open(temporary, "rb") as archive:
            while archive.read(1024 * 1024):
                pass

        temporary.replace(destination)
        return destination

    except Exception:
        temporary.unlink(missing_ok=True)
        raise

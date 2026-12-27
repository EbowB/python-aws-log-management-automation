from log_archiver import archive


def test_original_log_is_preserved_when_upload_fails(tmp_path, monkeypatch):
    source = tmp_path / "syslog.1"
    source.write_text("Important system log data\n" * 100)

    def fail_upload(*args, **kwargs):
        raise RuntimeError("Simulated S3 upload failure")

    monkeypatch.setattr(archive, "upload_archive", fail_upload)

    config = {
        "logs": {
            "directory": str(tmp_path),
            "patterns": ["syslog.[0-9]*"],
        },
        "aws": {
            "bucket": "test-bucket",
            "prefix": "linux-logs",
            "region": "us-east-2",
        },
        "archive": {
            "delete_local_after_upload": True,
        },
    }

    archive.archive_logs(config)

    assert source.exists()
    assert (tmp_path / "syslog.1.gz").exists()
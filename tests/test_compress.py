import gzip

from log_archiver.compress import compress_log, discover_logs


def test_discover_rotated_logs(tmp_path):
    (tmp_path / "syslog.1").write_text("rotated log")
    (tmp_path / "syslog").write_text("active log")
    (tmp_path / "syslog.2.gz").write_text("already compressed")

    discovered = discover_logs(str(tmp_path))

    assert [path.name for path in discovered] == ["syslog.1"]


def test_compress_log_creates_valid_gzip(tmp_path):
    source = tmp_path / "syslog.1"
    original_content = b"Example Linux system log content\n" * 100

    source.write_bytes(original_content)

    archive = compress_log(source)

    assert archive.exists()
    assert archive.name == "syslog.1.gz"

    with gzip.open(archive, "rb") as compressed:
        assert compressed.read() == original_content

    assert source.exists()
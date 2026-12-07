from pathlib import Path

import pytest

from hnx_project.tools import safe_read_text


def test_reads_file_inside_project(tmp_path: Path):
    (tmp_path / "notes.txt").write_text("hello", encoding="utf-8")
    assert safe_read_text(tmp_path, "notes.txt") == "hello"


def test_rejects_absolute_path(tmp_path: Path):
    target = tmp_path / "secret.txt"
    target.write_text("secret", encoding="utf-8")
    with pytest.raises(ValueError):
        safe_read_text(tmp_path, str(target))


def test_rejects_path_traversal(tmp_path: Path):
    outside = tmp_path.parent / "outside.txt"
    outside.write_text("secret", encoding="utf-8")
    with pytest.raises(PermissionError):
        safe_read_text(tmp_path, "../outside.txt")


def test_rejects_oversized_file(tmp_path: Path):
    (tmp_path / "large.txt").write_text("0123456789", encoding="utf-8")
    with pytest.raises(ValueError):
        safe_read_text(tmp_path, "large.txt", max_bytes=5)


def test_rejects_missing_file(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        safe_read_text(tmp_path, "missing.txt")

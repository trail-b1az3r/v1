"""Small, read-only tool examples with explicit filesystem boundaries."""

from __future__ import annotations

from pathlib import Path


def safe_read_text(
    project_root: str | Path,
    relative_path: str,
    *,
    max_bytes: int = 1_000_000,
) -> str:
    """Read a bounded UTF-8 text file contained within project_root.

    This helper is intentionally read-only. It rejects absolute paths,
    traversal outside the root, non-files, and oversized files.
    """
    if max_bytes <= 0:
        raise ValueError("max_bytes must be greater than zero.")

    requested = Path(relative_path)
    if requested.is_absolute():
        raise ValueError("Only project-relative paths are allowed.")

    root = Path(project_root).resolve(strict=True)
    target = (root / requested).resolve(strict=True)
    if target != root and root not in target.parents:
        raise PermissionError("Requested path is outside the project root.")
    if not target.is_file():
        raise ValueError("Requested path is not a regular file.")

    size = target.stat().st_size
    if size > max_bytes:
        raise ValueError(f"File is larger than the {max_bytes}-byte limit.")

    return target.read_text(encoding="utf-8")

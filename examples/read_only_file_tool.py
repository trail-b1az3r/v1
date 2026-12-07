"""Demonstrate the project-root-confined read-only file helper."""

from pathlib import Path

from hnx_project.tools import safe_read_text


def main() -> int:
    root = Path.cwd()
    print(safe_read_text(root, "README.md", max_bytes=100_000))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Command-line entry point for the starter project."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import sys
from collections.abc import Sequence

from hnx_project.hypernix import HyperNixNotInstalled, run_hypernix


def _installed_version(distribution: str) -> str:
    try:
        return importlib.metadata.version(distribution)
    except importlib.metadata.PackageNotFoundError:
        return "not installed"


def _status() -> int:
    print(f"hnx-project: {_installed_version('hnx-project')}")
    print(f"hypernix: {_installed_version('hypernix')}")
    print(f"torch: {_installed_version('torch')}")
    print(f"torch importable: {'yes' if importlib.util.find_spec('torch') else 'no'}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hnx-project",
        description="Project utilities and a thin HyperNix CLI adapter.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="show installed package versions without loading a model")
    hypernix = commands.add_parser("hypernix", help="delegate arguments to hnx / hypernix")
    hypernix.add_argument("args", nargs=argparse.REMAINDER, help="arguments passed to HyperNix")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "status":
        return _status()

    try:
        completed = run_hypernix(args.args)
    except HyperNixNotInstalled as exc:
        print(str(exc), file=sys.stderr)
        return 127

    if completed.stdout:
        print(completed.stdout, end="")
    if completed.stderr:
        print(completed.stderr, end="", file=sys.stderr)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())

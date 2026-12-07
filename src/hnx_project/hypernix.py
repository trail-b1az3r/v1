"""A narrow, shell-free adapter around the HyperNix command-line interface."""

from __future__ import annotations

import shutil
import subprocess
from collections.abc import Sequence


class HyperNixNotInstalled(RuntimeError):
    """Raised when neither supported HyperNix CLI executable is on PATH."""


def _find_hypernix_cli() -> str:
    for executable in ("hnx", "hypernix"):
        resolved = shutil.which(executable)
        if resolved:
            return resolved
    raise HyperNixNotInstalled(
        "HyperNix CLI not found. Activate the project environment and install "
        "the HyperNix dependency; then verify with hnx doctor."
    )


def run_hypernix(
    arguments: Sequence[str],
    *,
    timeout: float = 120.0,
    check: bool = False,
) -> subprocess.CompletedProcess[str]:
    """Run HyperNix with validated arguments and no shell interpretation.

    This function does not install dependencies, download models, or infer
    permissions. Callers must choose commands and approval boundaries.
    """
    if not arguments:
        raise ValueError("Provide at least one HyperNix subcommand or option.")
    if timeout <= 0:
        raise ValueError("timeout must be greater than zero.")

    normalized: list[str] = []
    for item in arguments:
        if not isinstance(item, str):
            raise TypeError("HyperNix arguments must be strings.")
        if chr(0) in item:
            raise ValueError("HyperNix arguments cannot contain NUL bytes.")
        normalized.append(item)

    executable = _find_hypernix_cli()
    return subprocess.run(
        [executable, *normalized],
        check=check,
        capture_output=True,
        text=True,
        timeout=timeout,
        shell=False,
    )

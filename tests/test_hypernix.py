import subprocess

import pytest

from hnx_project import hypernix


def test_hypernix_runner_uses_argument_array_and_no_shell(monkeypatch):
    monkeypatch.setattr(hypernix, "_find_hypernix_cli", lambda: "/usr/bin/hnx")
    seen = {}

    def fake_run(command, **kwargs):
        seen["command"] = command
        seen["kwargs"] = kwargs
        return subprocess.CompletedProcess(command, 0, "ok\n", "")

    monkeypatch.setattr(hypernix.subprocess, "run", fake_run)
    result = hypernix.run_hypernix(["doctor", "--json"])

    assert result.returncode == 0
    assert seen["command"] == ["/usr/bin/hnx", "doctor", "--json"]
    assert seen["kwargs"]["shell"] is False
    assert seen["kwargs"]["timeout"] == 120.0


def test_hypernix_runner_rejects_empty_arguments():
    with pytest.raises(ValueError):
        hypernix.run_hypernix([])


def test_hypernix_runner_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        hypernix.run_hypernix(["doctor", 1])  # type: ignore[list-item]


def test_hypernix_runner_rejects_nul_bytes():
    with pytest.raises(ValueError):
        hypernix.run_hypernix(["doctor" + chr(0)])


def test_hypernix_runner_rejects_non_positive_timeout():
    with pytest.raises(ValueError):
        hypernix.run_hypernix(["doctor"], timeout=0)

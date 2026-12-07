from hnx_project.cli import main


def test_status_is_safe_and_returns_success(capsys):
    assert main(["status"]) == 0
    output = capsys.readouterr().out
    assert "hnx-project:" in output
    assert "hypernix:" in output
    assert "torch:" in output

import pytest

from src.cli.main import cli, handle_deploy


def test_cli_deploy_success_returns_zero(capsys):
    rc = cli(["deploy", "manifest.yaml"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "Deploying agent from manifest: manifest.yaml" in out


def test_handle_deploy_failure_returns_nonzero(capsys):
    class DeployError(RuntimeError):
        pass

    def failing_deployer(_: str) -> None:
        raise DeployError("orchestrator unavailable")

    args = type("Args", (), {"manifest": "manifest.yaml"})
    rc = handle_deploy(args, deployer=failing_deployer)
    captured = capsys.readouterr()

    assert rc == 1
    assert "Deploy failed: orchestrator unavailable" in captured.err

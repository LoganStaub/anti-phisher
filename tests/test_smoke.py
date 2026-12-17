"""Smoke tests: the package imports and the CLI is wired up."""

from __future__ import annotations

from typer.testing import CliRunner

import phishhunter
from phishhunter.cli import app

runner = CliRunner()


def test_package_imports() -> None:
    assert phishhunter.__version__


def test_cli_shows_help() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "triage" in result.output


def test_triage_help_lists_flags() -> None:
    result = runner.invoke(app, ["triage", "--help"])
    assert result.exit_code == 0
    assert "--offline" in result.output
    assert "--json" in result.output

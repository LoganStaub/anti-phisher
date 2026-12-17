"""Command-line entry point: `phishhunter triage <path>`."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console

app = typer.Typer(
    name="phishhunter",
    help="Triage a suspicious .eml file into a SOC-style report.",
    no_args_is_help=True,
    add_completion=False,
)
console = Console()


@app.callback()
def main() -> None:
    """Phishing Hunter: triage a suspicious .eml file into a SOC-style report."""


@app.command()
def triage(
    path: Annotated[Path, typer.Argument(help="Path to the .eml file to triage.")],
    offline: Annotated[
        bool, typer.Option("--offline", help="Skip all network threat-intel lookups.")
    ] = False,
    json_output: Annotated[
        bool, typer.Option("--json", help="Emit the report as JSON instead of Markdown.")
    ] = False,
) -> None:
    """Analyze one .eml file and print a triage report."""
    # TODO: parse -> analyze -> (intel unless offline) -> score -> render.
    console.print("not implemented yet")


if __name__ == "__main__":
    app()

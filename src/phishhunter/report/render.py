"""Render a `Report` to Markdown or JSON."""

from __future__ import annotations

from pathlib import Path

from phishhunter.models import Report

TEMPLATES_DIR = Path(__file__).parent / "templates"


def render_markdown(report: Report) -> str:
    """Render the report with templates/report.md.j2.

    TODO: Jinja2 environment with autoescape and StrictUndefined; defang all indicators.
    """
    raise NotImplementedError("markdown rendering not implemented yet")


def render_json(report: Report) -> str:
    """Serialize the report to JSON.

    TODO: dataclasses.asdict + json.dumps with defanged indicators.
    """
    raise NotImplementedError("json rendering not implemented yet")

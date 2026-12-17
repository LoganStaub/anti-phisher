"""Parse a raw .eml file into an `Email` model."""

from __future__ import annotations

from pathlib import Path

from phishhunter.models import Email


def parse_eml(path: Path) -> Email:
    """Read an .eml file and return a populated `Email`.

    TODO: parse with the stdlib `email` package (policy=default), extract headers,
    text/HTML bodies, attachments metadata and indicators. Never render HTML or
    follow links.
    """
    raise NotImplementedError("parser not implemented yet")

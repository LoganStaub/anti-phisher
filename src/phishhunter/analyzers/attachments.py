"""Attachment analysis based on metadata only (never executed)."""

from __future__ import annotations

from phishhunter.models import Email, Finding


def analyze(email: Email) -> list[Finding]:
    """Flag dangerous attachment types, extension/MIME mismatches and double extensions.

    TODO: detect true type with python-magic from bytes in memory; compare to declared type.
    """
    return []

"""Lookalike-domain detection against known brands."""

from __future__ import annotations

from phishhunter.models import Email, Finding


def analyze(email: Email) -> list[Finding]:
    """Flag sender or link domains that imitate brands in config/brands.yaml.

    TODO: use tldextract + idna for punycode/homoglyphs and rapidfuzz for edit-distance matches.
    """
    return []

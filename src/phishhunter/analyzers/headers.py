"""Header analysis: sender identity, routing and header anomalies."""

from __future__ import annotations

from phishhunter.models import Email, Finding


def analyze(email: Email) -> list[Finding]:
    """Check From/Reply-To/Return-Path mismatches and suspicious Received chains.

    TODO: implement display-name spoofing, Reply-To divergence and Received hop checks.
    """
    return []

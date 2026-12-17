"""Healthcare-specific lure detection."""

from __future__ import annotations

from phishhunter.models import Email, Finding


def analyze(email: Email) -> list[Finding]:
    """Flag healthcare-themed social engineering using config/healthcare_lures.yaml.

    TODO: match lure phrases (EHR/portal, benefits, lab results, HIPAA notices) in subject and body.
    """
    return []

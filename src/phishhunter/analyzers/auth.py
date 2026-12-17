"""Email authentication results: SPF, DKIM and DMARC."""

from __future__ import annotations

from phishhunter.models import Email, Finding


def analyze(email: Email) -> list[Finding]:
    """Evaluate Authentication-Results headers and flag failures or missing results.

    TODO: parse Authentication-Results with authres; score fail/softfail/none per mechanism.
    """
    return []

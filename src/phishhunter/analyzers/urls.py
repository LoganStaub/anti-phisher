"""URL analysis for links found in the message body."""

from __future__ import annotations

from phishhunter.models import Email, Finding


def analyze(email: Email) -> list[Finding]:
    """Flag risky URLs: shorteners, raw IPs, mismatched anchor text, odd ports or TLDs.

    TODO: extract links with beautifulsoup4, compare href to visible text,
    check config/shorteners.txt.
    """
    return []

"""MITRE ATT&CK technique lookups used to annotate findings in the report."""

from __future__ import annotations

# TODO: map technique IDs (e.g. T1566.001, T1566.002) to names and URLs.
TECHNIQUES: dict[str, str] = {}


def technique_name(attack_id: str) -> str | None:
    """Return the human-readable name for an ATT&CK technique ID, if known."""
    return TECHNIQUES.get(attack_id)

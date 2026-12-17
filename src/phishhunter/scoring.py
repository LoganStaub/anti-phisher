"""Turn findings into a numeric score and verdict using config/weights.yaml."""

from __future__ import annotations

from phishhunter.models import Finding


def score(findings: list[Finding]) -> tuple[int, str]:
    """Return (total_points, verdict) for a list of findings.

    TODO: load weights and verdict thresholds from config/weights.yaml.
    """
    raise NotImplementedError("scoring not implemented yet")

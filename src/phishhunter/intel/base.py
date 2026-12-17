"""Common interface for threat-intel providers."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol, runtime_checkable

from phishhunter.models import Indicator


@dataclass(slots=True)
class IntelResult:
    """A provider's verdict for one indicator."""

    provider: str
    indicator: Indicator
    malicious: bool | None = None  # None means unknown / not found
    summary: str = ""
    raw: dict[str, object] = field(default_factory=dict)


@runtime_checkable
class Provider(Protocol):
    """A threat-intel source that can look up a single indicator."""

    name: str

    def lookup(self, indicator: Indicator) -> IntelResult | None:
        """Return a result for the indicator, or None if unsupported or not found."""
        ...

"""On-disk cache for threat-intel responses, stored under .cache/ (git-ignored)."""

from __future__ import annotations

from pathlib import Path

DEFAULT_CACHE_DIR = Path(".cache") / "intel"


class IntelCache:
    """Simple key/value cache with a TTL.

    TODO: JSON files keyed by sha256(provider + indicator), with expiry.
    """

    def __init__(self, directory: Path = DEFAULT_CACHE_DIR, ttl_seconds: int = 86_400) -> None:
        self.directory = directory
        self.ttl_seconds = ttl_seconds

    def get(self, key: str) -> dict[str, object] | None:
        """Return a cached value, or None if missing or expired."""
        return None

    def set(self, key: str, value: dict[str, object]) -> None:
        """Store a value."""
        # TODO: write atomically.

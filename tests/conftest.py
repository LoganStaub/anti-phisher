"""Shared pytest fixtures."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def fixture_path() -> Callable[..., Path]:
    """Return a helper that builds a path under tests/fixtures/.

    Usage: fixture_path("eml", "sample.eml")
    """

    def _path(*parts: str) -> Path:
        return FIXTURES_DIR.joinpath(*parts)

    return _path

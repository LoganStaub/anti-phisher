"""Defang indicators so reports never contain clickable links or addresses."""

from __future__ import annotations


def defang(value: str) -> str:
    """Return a defanged copy of a URL, domain, IP or email address.

    TODO: hxxp(s), [.] for dots, [@] for at signs, [:] for scheme separators.
    """
    raise NotImplementedError("defang not implemented yet")

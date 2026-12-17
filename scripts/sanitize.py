"""Sanitize a real .eml into a shareable test fixture.

Intended use: replace real names, addresses and domains with example.com / .test /
.invalid placeholders and strip tracking tokens before anything goes into
tests/fixtures/eml/.
"""

from __future__ import annotations

import sys


def main(argv: list[str]) -> int:
    """TODO: read an .eml, rewrite PII and domains, write the sanitized copy."""
    print("not implemented yet", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

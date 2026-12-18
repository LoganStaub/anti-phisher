"""The synthetic .eml fixtures parse and carry the traits each one is meant to show."""

from __future__ import annotations

from email import policy
from email.parser import BytesParser


def _load(fixture_path, name):
    return BytesParser(policy=policy.default).parsebytes(fixture_path("eml", name).read_bytes())


def test_clean_has_no_reply_to(fixture_path) -> None:
    msg = _load(fixture_path, "clean.eml")
    assert msg["Reply-To"] is None
    assert msg["From"].addresses[0].domain == "example.com"


def test_reply_to_differs_from_sender(fixture_path) -> None:
    msg = _load(fixture_path, "reply_to_mismatch.eml")
    assert msg["From"].addresses[0].domain != msg["Reply-To"].addresses[0].domain


def test_lookalike_lure_links_to_lookalike(fixture_path) -> None:
    msg = _load(fixture_path, "healthcare_lookalike_login.eml")
    html = msg.get_body(preferencelist=("html",)).get_content()
    assert 'href="https://portal.examp1e-health.test/login' in html
    assert "lab results" in msg["Subject"]

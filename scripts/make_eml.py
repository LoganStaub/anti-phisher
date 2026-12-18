"""Build synthetic .eml test fixtures.

Only reserved names (example.com, .test, .invalid) are used, so fixtures never point
at real infrastructure. Run `python scripts/make_eml.py` to regenerate tests/fixtures/eml/.
"""

from __future__ import annotations

from email.message import EmailMessage
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "eml"
# Fixed date keeps regenerated fixtures byte-identical.
DATE = "Thu, 17 Dec 2026 09:00:00 +0000"


def build_eml(
    *,
    from_addr: str,
    to_addr: str,
    subject: str,
    body: str,
    html: str | None = None,
    reply_to: str | None = None,
    message_id: str,
    date: str = DATE,
) -> bytes:
    """Return a raw RFC 5322 message; adds a text/html alternative when `html` is given."""
    msg = EmailMessage()
    msg["From"] = from_addr
    msg["To"] = to_addr
    msg["Subject"] = subject
    msg["Date"] = date
    msg["Message-ID"] = message_id
    if reply_to:
        msg["Reply-To"] = reply_to
    msg.set_content(body)
    if html:
        msg.add_alternative(html, subtype="html")
    return msg.as_bytes()


FIXTURES: dict[str, dict[str, str]] = {
    "clean.eml": {
        "from_addr": "Example Health IT <it-support@example.com>",
        "to_addr": "staff@example.com",
        "subject": "Scheduled maintenance this Saturday",
        "body": (
            "Hi team,\n\n"
            "The scheduling system will be offline Saturday 02:00-04:00 for patching.\n"
            "No action is needed.\n\n"
            "Example Health IT\n"
        ),
        "message_id": "<clean-0001@example.com>",
    },
    "reply_to_mismatch.eml": {
        "from_addr": "Dr. Jane Doe <jane.doe@example.com>",
        "to_addr": "billing@example.com",
        "reply_to": "jane.doe.office@freemail.test",
        "subject": "Quick favor - vendor invoice",
        "body": (
            "Hi,\n\n"
            "Can you process the attached vendor invoice today? I'm in clinic and can't "
            "take calls. Reply here and I'll send the wire details.\n\n"
            "Jane\n"
        ),
        "message_id": "<rtm-0001@example.com>",
    },
    "healthcare_lookalike_login.eml": {
        "from_addr": "Example Health Patient Portal <no-reply@examp1e-health.test>",
        "to_addr": "patient@example.com",
        "subject": "Your lab results are ready - verify your account",
        "body": (
            "Your new lab results are available in the patient portal.\n\n"
            "For HIPAA compliance, you must verify your account within 24 hours or "
            "access will be suspended:\n"
            "https://portal.examp1e-health.test/login?next=/lab-results\n\n"
            "Example Health Patient Portal\n"
        ),
        "html": (
            "<p>Your new lab results are available in the patient portal.</p>"
            "<p>For HIPAA compliance, you must verify your account within 24 hours or "
            "access will be suspended:</p>"
            '<p><a href="https://portal.examp1e-health.test/login?next=/lab-results">'
            "https://portal.example.com/login</a></p>"
            "<p>Example Health Patient Portal</p>"
        ),
        "message_id": "<lure-0001@examp1e-health.test>",
    },
}


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, params in FIXTURES.items():
        (OUT_DIR / name).write_bytes(build_eml(**params))
        print(OUT_DIR / name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

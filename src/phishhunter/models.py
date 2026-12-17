"""Core data model shared by the parser, analyzers, scoring and report renderer."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum


class IndicatorType(StrEnum):
    """Kinds of observables extracted from an email."""

    URL = "url"
    DOMAIN = "domain"
    IP = "ip"
    EMAIL = "email"
    SHA256 = "sha256"


@dataclass(slots=True)
class Indicator:
    """An observable (IOC) pulled from the message. `value` is stored raw, defanged on output."""

    type: IndicatorType
    value: str
    source: str = ""  # where it came from, e.g. "body_html", "header:Reply-To"


@dataclass(slots=True)
class Attachment:
    """Metadata about one attachment. Content is hashed, never executed or written to disk."""

    filename: str
    declared_type: str
    detected_type: str | None = None
    size: int = 0
    sha256: str = ""


@dataclass(slots=True)
class Email:
    """A parsed message, ready for analysis."""

    path: str
    subject: str = ""
    from_addr: str = ""
    reply_to: str | None = None
    return_path: str | None = None
    to: list[str] = field(default_factory=list)
    date: datetime | None = None
    message_id: str | None = None
    headers: list[tuple[str, str]] = field(default_factory=list)
    body_text: str = ""
    body_html: str = ""
    indicators: list[Indicator] = field(default_factory=list)
    attachments: list[Attachment] = field(default_factory=list)


@dataclass(slots=True)
class Finding:
    """One rule hit produced by an analyzer."""

    rule_id: str
    points: int
    reason: str
    evidence: list[str] = field(default_factory=list)
    attack_ids: list[str] = field(default_factory=list)  # MITRE ATT&CK technique IDs


@dataclass(slots=True)
class Report:
    """The final triage result for one email."""

    email: Email
    findings: list[Finding] = field(default_factory=list)
    score: int = 0
    verdict: str = "unknown"
    generated_at: datetime | None = None
    offline: bool = True

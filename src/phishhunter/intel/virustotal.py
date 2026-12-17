"""VirusTotal v3 provider."""

from __future__ import annotations

from pydantic import SecretStr

from phishhunter.intel.base import IntelResult
from phishhunter.models import Indicator


class VirusTotalProvider:
    """Looks up URLs, domains, IPs and file hashes on VirusTotal."""

    name = "virustotal"

    def __init__(self, api_key: SecretStr) -> None:
        self._api_key = api_key

    def lookup(self, indicator: Indicator) -> IntelResult | None:
        """Query VirusTotal for one indicator.

        TODO: httpx client with timeouts, tenacity retry on 429/5xx, hash-only lookups
        (never upload files), cache responses via intel.cache.
        """
        return None

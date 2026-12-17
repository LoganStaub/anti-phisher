"""abuse.ch URLhaus provider."""

from __future__ import annotations

from pydantic import SecretStr

from phishhunter.intel.base import IntelResult
from phishhunter.models import Indicator


class URLhausProvider:
    """Looks up URLs, hosts and payload hashes on URLhaus."""

    name = "urlhaus"

    def __init__(self, auth_key: SecretStr) -> None:
        self._auth_key = auth_key

    def lookup(self, indicator: Indicator) -> IntelResult | None:
        """Query URLhaus for one indicator.

        TODO: POST to the URLhaus API with the Auth-Key header, retry with tenacity,
        cache responses via intel.cache.
        """
        return None

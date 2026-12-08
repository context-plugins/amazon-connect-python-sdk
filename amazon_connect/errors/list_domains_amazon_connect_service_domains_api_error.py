from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDomainsAmazonConnectServiceDomainsApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDomainsAmazonConnectServiceDomainsApiError:
    def map(self, status_code: int, content: bytes) -> ListDomainsAmazonConnectServiceDomainsApiErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_domains_amazon_connect_service_domains_api_error_mapper: Final[
    ErrorMapper[ListDomainsAmazonConnectServiceDomainsApiErrorBody]
] = _ListDomainsAmazonConnectServiceDomainsApiError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDomainsAmazonConnectServiceDomainApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDomainsAmazonConnectServiceDomainApiError:
    def map(self, status_code: int, content: bytes) -> ListDomainsAmazonConnectServiceDomainApiErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_domains_amazon_connect_service_domain_api_error_mapper: Final[
    ErrorMapper[ListDomainsAmazonConnectServiceDomainApiErrorBody]
] = _ListDomainsAmazonConnectServiceDomainApiError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDomainAmazonConnectServiceDomainApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDomainAmazonConnectServiceDomainApiError:
    def map(self, status_code: int, content: bytes) -> UpdateDomainAmazonConnectServiceDomainApiErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_domain_amazon_connect_service_domain_api_error_mapper: Final[
    ErrorMapper[UpdateDomainAmazonConnectServiceDomainApiErrorBody]
] = _UpdateDomainAmazonConnectServiceDomainApiError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDomainAmazonConnectServiceDomainApiPostErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDomainAmazonConnectServiceDomainApiPostError:
    def map(self, status_code: int, content: bytes) -> DeleteDomainAmazonConnectServiceDomainApiPostErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_domain_amazon_connect_service_domain_api_post_error_mapper: Final[
    ErrorMapper[DeleteDomainAmazonConnectServiceDomainApiPostErrorBody]
] = _DeleteDomainAmazonConnectServiceDomainApiPostError()

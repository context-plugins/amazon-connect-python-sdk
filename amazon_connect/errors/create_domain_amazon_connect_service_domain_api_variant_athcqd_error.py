from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDomainAmazonConnectServiceDomainApiVariantAthcqdError:
    def map(self, status_code: int, content: bytes) -> CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_domain_amazon_connect_service_domain_api_variant_athcqd_error_mapper: Final[
    ErrorMapper[CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody]
] = _CreateDomainAmazonConnectServiceDomainApiVariantAthcqdError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.app_integrations_invalid_request_exception import AppIntegrationsInvalidRequestException
from ..models.app_integrations_resource_not_found_exception import AppIntegrationsResourceNotFoundException
from ..models.internal_service_error import InternalServiceError
from ..models.resource_quota_exceeded_exception import ResourceQuotaExceededException

CreateDataIntegrationAssociationErrorBody: TypeAlias = (
    AppIntegrationsInvalidRequestException
    | AccessDeniedException
    | AppIntegrationsResourceNotFoundException
    | ResourceQuotaExceededException
    | InternalServiceError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateDataIntegrationAssociationError:
    def map(self, status_code: int, content: bytes) -> CreateDataIntegrationAssociationErrorBody:
        match status_code:
            case 400:
                return decode_json[AppIntegrationsInvalidRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[AppIntegrationsResourceNotFoundException](content)
            case 429:
                return decode_json[ResourceQuotaExceededException](content)
            case 500:
                return decode_json[InternalServiceError](content)
            case _:
                return RawError(status_code, content)


create_data_integration_association_error_mapper: Final[
    ErrorMapper[CreateDataIntegrationAssociationErrorBody]
] = _CreateDataIntegrationAssociationError()

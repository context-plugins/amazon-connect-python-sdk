from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.app_integrations_invalid_request_exception import AppIntegrationsInvalidRequestException
from ..models.app_integrations_resource_not_found_exception import AppIntegrationsResourceNotFoundException
from ..models.internal_service_error import InternalServiceError
from ..models.throttling_exception import ThrottlingException

UpdateDataIntegrationAssociationErrorBody: TypeAlias = (
    AppIntegrationsInvalidRequestException
    | AccessDeniedException
    | AppIntegrationsResourceNotFoundException
    | ThrottlingException
    | InternalServiceError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateDataIntegrationAssociationError:
    def map(self, status_code: int, content: bytes) -> UpdateDataIntegrationAssociationErrorBody:
        match status_code:
            case 400:
                return decode_json[AppIntegrationsInvalidRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[AppIntegrationsResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceError](content)
            case _:
                return RawError(status_code, content)


update_data_integration_association_error_mapper: Final[
    ErrorMapper[UpdateDataIntegrationAssociationErrorBody]
] = _UpdateDataIntegrationAssociationError()

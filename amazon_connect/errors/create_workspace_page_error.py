from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.duplicate_resource_exception import DuplicateResourceException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException

CreateWorkspacePageErrorBody: TypeAlias = (
    InvalidParameterException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | DuplicateResourceException
    | LimitExceededException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateWorkspacePageError:
    def map(self, status_code: int, content: bytes) -> CreateWorkspacePageErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[DuplicateResourceException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


create_workspace_page_error_mapper: Final[ErrorMapper[CreateWorkspacePageErrorBody]] = _CreateWorkspacePageError()

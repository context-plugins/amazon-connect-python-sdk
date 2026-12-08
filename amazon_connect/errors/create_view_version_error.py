from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_in_use_exception import ResourceInUseException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.too_many_requests_exception import TooManyRequestsException

CreateViewVersionErrorBody: TypeAlias = (
    InvalidParameterException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | ResourceInUseException
    | TooManyRequestsException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateViewVersionError:
    def map(self, status_code: int, content: bytes) -> CreateViewVersionErrorBody:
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
                return decode_json[ResourceInUseException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


create_view_version_error_mapper: Final[ErrorMapper[CreateViewVersionErrorBody]] = _CreateViewVersionError()

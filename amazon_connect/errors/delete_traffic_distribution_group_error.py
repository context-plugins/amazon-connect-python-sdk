from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_in_use_exception import ResourceInUseException
from ..models.throttling_exception import ThrottlingException

DeleteTrafficDistributionGroupErrorBody: TypeAlias = (
    InvalidRequestException
    | AccessDeniedException
    | ResourceInUseException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteTrafficDistributionGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteTrafficDistributionGroupErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ResourceInUseException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


delete_traffic_distribution_group_error_mapper: Final[
    ErrorMapper[DeleteTrafficDistributionGroupErrorBody]
] = _DeleteTrafficDistributionGroupError()

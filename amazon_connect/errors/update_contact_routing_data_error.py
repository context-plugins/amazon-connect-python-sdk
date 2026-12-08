from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_active_region_exception import InvalidActiveRegionException
from ..models.resource_conflict_exception import ResourceConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

UpdateContactRoutingDataErrorBody: TypeAlias = (
    InvalidActiveRegionException
    | AccessDeniedException
    | ResourceNotFoundException
    | ResourceConflictException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateContactRoutingDataError:
    def map(self, status_code: int, content: bytes) -> UpdateContactRoutingDataErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidActiveRegionException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ResourceConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


update_contact_routing_data_error_mapper: Final[
    ErrorMapper[UpdateContactRoutingDataErrorBody]
] = _UpdateContactRoutingDataError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_not_found_exception import ContactNotFoundException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_active_region_exception import InvalidActiveRegionException
from ..models.resource_not_found_exception import ResourceNotFoundException

StopContactErrorBody: TypeAlias = (
    InvalidActiveRegionException
    | ResourceNotFoundException
    | ContactNotFoundException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StopContactError:
    def map(self, status_code: int, content: bytes) -> StopContactErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidActiveRegionException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 410:
                return decode_json[ContactNotFoundException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


stop_contact_error_mapper: Final[ErrorMapper[StopContactErrorBody]] = _StopContactError()

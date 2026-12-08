from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_active_region_exception import InvalidActiveRegionException
from ..models.resource_not_found_exception import ResourceNotFoundException

SuspendContactRecordingErrorBody: TypeAlias = (
    InvalidActiveRegionException | ResourceNotFoundException | InternalServiceException | RawError
)


@dataclass(frozen=True, slots=True)
class _SuspendContactRecordingError:
    def map(self, status_code: int, content: bytes) -> SuspendContactRecordingErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidActiveRegionException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


suspend_contact_recording_error_mapper: Final[
    ErrorMapper[SuspendContactRecordingErrorBody]
] = _SuspendContactRecordingError()

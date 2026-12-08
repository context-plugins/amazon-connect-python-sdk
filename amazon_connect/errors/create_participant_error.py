from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException

CreateParticipantErrorBody: TypeAlias = (
    InvalidRequestException
    | ServiceQuotaExceededException
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateParticipantError:
    def map(self, status_code: int, content: bytes) -> CreateParticipantErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


create_participant_error_mapper: Final[ErrorMapper[CreateParticipantErrorBody]] = _CreateParticipantError()

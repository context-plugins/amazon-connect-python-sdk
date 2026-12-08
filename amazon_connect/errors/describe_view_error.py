from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.participant_connect_access_denied_exception import ParticipantConnectAccessDeniedException
from ..models.participant_connect_internal_server_exception import ParticipantConnectInternalServerException
from ..models.participant_connect_resource_not_found_exception import ParticipantConnectResourceNotFoundException
from ..models.participant_connect_throttling_exception import ParticipantConnectThrottlingException
from ..models.participant_connect_validation_exception import ParticipantConnectValidationException

DescribeViewErrorBody: TypeAlias = (
    ParticipantConnectValidationException
    | ParticipantConnectAccessDeniedException
    | ParticipantConnectResourceNotFoundException
    | ParticipantConnectThrottlingException
    | ParticipantConnectInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeViewError:
    def map(self, status_code: int, content: bytes) -> DescribeViewErrorBody:
        match status_code:
            case 400:
                return decode_json[ParticipantConnectValidationException](content)
            case 403:
                return decode_json[ParticipantConnectAccessDeniedException](content)
            case 404:
                return decode_json[ParticipantConnectResourceNotFoundException](content)
            case 429:
                return decode_json[ParticipantConnectThrottlingException](content)
            case 500:
                return decode_json[ParticipantConnectInternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_view_error_mapper: Final[ErrorMapper[DescribeViewErrorBody]] = _DescribeViewError()

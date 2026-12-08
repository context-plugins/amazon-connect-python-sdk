from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.destination_not_allowed_exception import DestinationNotAllowedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

StartOutboundVoiceContactErrorBody: TypeAlias = (
    InvalidParameterException
    | DestinationNotAllowedException
    | ResourceNotFoundException
    | LimitExceededException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartOutboundVoiceContactError:
    def map(self, status_code: int, content: bytes) -> StartOutboundVoiceContactErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 403:
                return decode_json[DestinationNotAllowedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


start_outbound_voice_contact_error_mapper: Final[
    ErrorMapper[StartOutboundVoiceContactErrorBody]
] = _StartOutboundVoiceContactError()

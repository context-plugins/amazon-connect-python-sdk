from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

StartOutboundChatContactErrorBody: TypeAlias = (
    InvalidRequestException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | LimitExceededException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartOutboundChatContactError:
    def map(self, status_code: int, content: bytes) -> StartOutboundChatContactErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


start_outbound_chat_contact_error_mapper: Final[
    ErrorMapper[StartOutboundChatContactErrorBody]
] = _StartOutboundChatContactError()

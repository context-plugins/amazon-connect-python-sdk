from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_conflict_exception import ResourceConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

UpdateOutboundEmailContactMessageErrorBody: TypeAlias = (
    InvalidRequestException
    | AccessDeniedException
    | ResourceNotFoundException
    | ResourceConflictException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateOutboundEmailContactMessageError:
    def map(self, status_code: int, content: bytes) -> UpdateOutboundEmailContactMessageErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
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


update_outbound_email_contact_message_error_mapper: Final[
    ErrorMapper[UpdateOutboundEmailContactMessageErrorBody]
] = _UpdateOutboundEmailContactMessageError()

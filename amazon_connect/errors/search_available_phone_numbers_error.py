from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.throttling_exception import ThrottlingException

SearchAvailablePhoneNumbersErrorBody: TypeAlias = (
    InvalidParameterException | AccessDeniedException | ThrottlingException | InternalServiceException | RawError
)


@dataclass(frozen=True, slots=True)
class _SearchAvailablePhoneNumbersError:
    def map(self, status_code: int, content: bytes) -> SearchAvailablePhoneNumbersErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


search_available_phone_numbers_error_mapper: Final[
    ErrorMapper[SearchAvailablePhoneNumbersErrorBody]
] = _SearchAvailablePhoneNumbersError()

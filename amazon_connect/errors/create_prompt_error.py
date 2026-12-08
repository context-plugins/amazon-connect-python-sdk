from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.duplicate_resource_exception import DuplicateResourceException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.limit_exceeded_exception import LimitExceededException

CreatePromptErrorBody: TypeAlias = (
    InvalidParameterException
    | DuplicateResourceException
    | LimitExceededException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreatePromptError:
    def map(self, status_code: int, content: bytes) -> CreatePromptErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 409:
                return decode_json[DuplicateResourceException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


create_prompt_error_mapper: Final[ErrorMapper[CreatePromptErrorBody]] = _CreatePromptError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.resource_conflict_exception import ResourceConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException

AssociateBotErrorBody: TypeAlias = (
    InvalidRequestException
    | ServiceQuotaExceededException
    | ResourceNotFoundException
    | ResourceConflictException
    | LimitExceededException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _AssociateBotError:
    def map(self, status_code: int, content: bytes) -> AssociateBotErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ResourceConflictException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


associate_bot_error_mapper: Final[ErrorMapper[AssociateBotErrorBody]] = _AssociateBotError()

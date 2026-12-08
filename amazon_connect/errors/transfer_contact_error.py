from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.idempotency_exception import IdempotencyException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException

TransferContactErrorBody: TypeAlias = (
    InvalidRequestException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | IdempotencyException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _TransferContactError:
    def map(self, status_code: int, content: bytes) -> TransferContactErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[IdempotencyException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


transfer_contact_error_mapper: Final[ErrorMapper[TransferContactErrorBody]] = _TransferContactError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.cases_access_denied_exception import CasesAccessDeniedException
from ..models.cases_conflict_exception import CasesConflictException
from ..models.cases_resource_not_found_exception import CasesResourceNotFoundException
from ..models.cases_service_quota_exceeded_exception import CasesServiceQuotaExceededException
from ..models.cases_throttling_exception import CasesThrottlingException
from ..models.internal_server_exception import InternalServerException
from ..models.validation_exception import ValidationException

BatchCreateRelatedItemErrorBody: TypeAlias = (
    ValidationException
    | CasesServiceQuotaExceededException
    | CasesAccessDeniedException
    | CasesResourceNotFoundException
    | CasesConflictException
    | CasesThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchCreateRelatedItemError:
    def map(self, status_code: int, content: bytes) -> BatchCreateRelatedItemErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[CasesServiceQuotaExceededException](content)
            case 403:
                return decode_json[CasesAccessDeniedException](content)
            case 404:
                return decode_json[CasesResourceNotFoundException](content)
            case 409:
                return decode_json[CasesConflictException](content)
            case 429:
                return decode_json[CasesThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_create_related_item_error_mapper: Final[
    ErrorMapper[BatchCreateRelatedItemErrorBody]
] = _BatchCreateRelatedItemError()

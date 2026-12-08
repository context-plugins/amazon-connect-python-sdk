from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.cases_access_denied_exception import CasesAccessDeniedException
from ..models.cases_conflict_exception import CasesConflictException
from ..models.cases_service_quota_exceeded_exception import CasesServiceQuotaExceededException
from ..models.cases_throttling_exception import CasesThrottlingException
from ..models.internal_server_exception import InternalServerException
from ..models.validation_exception import ValidationException

CreateDomainErrorBody: TypeAlias = (
    ValidationException
    | CasesServiceQuotaExceededException
    | CasesAccessDeniedException
    | CasesConflictException
    | CasesThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateDomainError:
    def map(self, status_code: int, content: bytes) -> CreateDomainErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[CasesServiceQuotaExceededException](content)
            case 403:
                return decode_json[CasesAccessDeniedException](content)
            case 409:
                return decode_json[CasesConflictException](content)
            case 429:
                return decode_json[CasesThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


create_domain_error_mapper: Final[ErrorMapper[CreateDomainErrorBody]] = _CreateDomainError()

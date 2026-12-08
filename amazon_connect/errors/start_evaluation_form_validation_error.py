from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_conflict_exception import ResourceConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException

StartEvaluationFormValidationErrorBody: TypeAlias = (
    InvalidParameterException
    | ServiceQuotaExceededException
    | ResourceNotFoundException
    | ResourceConflictException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartEvaluationFormValidationError:
    def map(self, status_code: int, content: bytes) -> StartEvaluationFormValidationErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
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


start_evaluation_form_validation_error_mapper: Final[
    ErrorMapper[StartEvaluationFormValidationErrorBody]
] = _StartEvaluationFormValidationError()

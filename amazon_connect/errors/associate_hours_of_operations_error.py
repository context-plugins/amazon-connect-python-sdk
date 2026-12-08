from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conditional_operation_failed_exception import ConditionalOperationFailedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException

AssociateHoursOfOperationsErrorBody: TypeAlias = (
    InvalidParameterException
    | ServiceQuotaExceededException
    | ResourceNotFoundException
    | ConditionalOperationFailedException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _AssociateHoursOfOperationsError:
    def map(self, status_code: int, content: bytes) -> AssociateHoursOfOperationsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConditionalOperationFailedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


associate_hours_of_operations_error_mapper: Final[
    ErrorMapper[AssociateHoursOfOperationsErrorBody]
] = _AssociateHoursOfOperationsError()

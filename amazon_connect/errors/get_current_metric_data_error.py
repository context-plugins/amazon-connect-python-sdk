from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

GetCurrentMetricDataErrorBody: TypeAlias = (
    InvalidParameterException | ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetCurrentMetricDataError:
    def map(self, status_code: int, content: bytes) -> GetCurrentMetricDataErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


get_current_metric_data_error_mapper: Final[ErrorMapper[GetCurrentMetricDataErrorBody]] = _GetCurrentMetricDataError()

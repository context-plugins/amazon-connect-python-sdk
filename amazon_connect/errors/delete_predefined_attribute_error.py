from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_in_use_exception import ResourceInUseException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

DeletePredefinedAttributeErrorBody: TypeAlias = (
    InvalidParameterException
    | ResourceNotFoundException
    | ResourceInUseException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeletePredefinedAttributeError:
    def map(self, status_code: int, content: bytes) -> DeletePredefinedAttributeErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ResourceInUseException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


delete_predefined_attribute_error_mapper: Final[
    ErrorMapper[DeletePredefinedAttributeErrorBody]
] = _DeletePredefinedAttributeError()

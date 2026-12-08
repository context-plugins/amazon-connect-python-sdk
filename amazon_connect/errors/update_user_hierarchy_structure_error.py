from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_in_use_exception_amazon_connect_service_operations_api import (
    ResourceInUseExceptionAmazonConnectServiceOperationsApi,
)
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

UpdateUserHierarchyStructureErrorBody: TypeAlias = (
    InvalidParameterException
    | ResourceNotFoundException
    | ResourceInUseExceptionAmazonConnectServiceOperationsApi
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateUserHierarchyStructureError:
    def map(self, status_code: int, content: bytes) -> UpdateUserHierarchyStructureErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ResourceInUseExceptionAmazonConnectServiceOperationsApi](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


update_user_hierarchy_structure_error_mapper: Final[
    ErrorMapper[UpdateUserHierarchyStructureErrorBody]
] = _UpdateUserHierarchyStructureError()

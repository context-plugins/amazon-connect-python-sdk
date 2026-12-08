from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.duplicate_resource_exception import DuplicateResourceException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

UpdateUserHierarchyGroupNameErrorBody: TypeAlias = (
    InvalidParameterException
    | ResourceNotFoundException
    | DuplicateResourceException
    | ThrottlingException
    | InternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateUserHierarchyGroupNameError:
    def map(self, status_code: int, content: bytes) -> UpdateUserHierarchyGroupNameErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[DuplicateResourceException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


update_user_hierarchy_group_name_error_mapper: Final[
    ErrorMapper[UpdateUserHierarchyGroupNameErrorBody]
] = _UpdateUserHierarchyGroupNameError()

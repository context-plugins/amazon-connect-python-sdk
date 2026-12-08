from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException

GetContactAttributesErrorBody: TypeAlias = (
    InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetContactAttributesError:
    def map(self, status_code: int, content: bytes) -> GetContactAttributesErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


get_contact_attributes_error_mapper: Final[ErrorMapper[GetContactAttributesErrorBody]] = _GetContactAttributesError()

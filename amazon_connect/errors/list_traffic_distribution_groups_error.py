from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_service_exception import InternalServiceException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.throttling_exception import ThrottlingException

ListTrafficDistributionGroupsErrorBody: TypeAlias = (
    InvalidRequestException | AccessDeniedException | ThrottlingException | InternalServiceException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListTrafficDistributionGroupsError:
    def map(self, status_code: int, content: bytes) -> ListTrafficDistributionGroupsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServiceException](content)
            case _:
                return RawError(status_code, content)


list_traffic_distribution_groups_error_mapper: Final[
    ErrorMapper[ListTrafficDistributionGroupsErrorBody]
] = _ListTrafficDistributionGroupsError()

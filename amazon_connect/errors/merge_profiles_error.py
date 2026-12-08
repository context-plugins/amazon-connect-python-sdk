from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.profile_internal_server_exception import ProfileInternalServerException
from ..models.profile_resource_not_found_exception import ProfileResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

MergeProfilesErrorBody: TypeAlias = (
    BadRequestException
    | ProfileResourceNotFoundException
    | ThrottlingException
    | ProfileInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _MergeProfilesError:
    def map(self, status_code: int, content: bytes) -> MergeProfilesErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 404:
                return decode_json[ProfileResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[ProfileInternalServerException](content)
            case _:
                return RawError(status_code, content)


merge_profiles_error_mapper: Final[ErrorMapper[MergeProfilesErrorBody]] = _MergeProfilesError()

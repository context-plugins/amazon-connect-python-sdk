from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_request_exception import BadRequestException
from ..models.profile_internal_server_exception import ProfileInternalServerException
from ..models.throttling_exception import ThrottlingException

ListRecommenderRecipesErrorBody: TypeAlias = (
    BadRequestException | AccessDeniedException | ThrottlingException | ProfileInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListRecommenderRecipesError:
    def map(self, status_code: int, content: bytes) -> ListRecommenderRecipesErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[ProfileInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_recommender_recipes_error_mapper: Final[
    ErrorMapper[ListRecommenderRecipesErrorBody]
] = _ListRecommenderRecipesError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForResourceAmazonConnectServiceTagsApiPostError:
    def map(self, status_code: int, content: bytes) -> ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource_amazon_connect_service_tags_api_post_error_mapper: Final[
    ErrorMapper[ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody]
] = _ListTagsForResourceAmazonConnectServiceTagsApiPostError()

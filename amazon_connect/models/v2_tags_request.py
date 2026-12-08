from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2TagsRequest(SdkBaseModel):
    tags: dict[str, str]


class V2TagsRequestDict(TypedDict):
    tags: dict[str, str]

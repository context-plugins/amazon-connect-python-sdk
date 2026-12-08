from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequestTagResource(SdkBaseModel):
    tags: dict[str, str]
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class TagsRequestTagResourceDict(TypedDict):
    tags: dict[str, str]

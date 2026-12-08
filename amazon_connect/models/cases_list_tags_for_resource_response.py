from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CasesListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class CasesListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]

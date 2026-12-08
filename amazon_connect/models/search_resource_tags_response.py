from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_set import TagSet, TagSetDict


class SearchResourceTagsResponse(SdkBaseModel):
    tags: Optional[list[TagSet]] = Field(default=UNSET, alias="Tags")
    """A list of tags used in the Connect Customer instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class SearchResourceTagsResponseDict(TypedDict):
    tags: NotRequired[list[TagSetDict]]
    next_token: NotRequired[str]

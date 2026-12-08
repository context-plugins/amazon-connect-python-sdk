from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .view import View, ViewDict


class SearchViewsResponse(SdkBaseModel):
    views: Optional[list[View]] = Field(default=UNSET, alias="Views")
    """A list of views that match the search criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate total number of views that match the search criteria."""


class SearchViewsResponseDict(TypedDict):
    views: NotRequired[list[ViewDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

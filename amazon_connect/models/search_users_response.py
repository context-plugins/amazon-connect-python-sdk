from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_search_summary import UserSearchSummary, UserSearchSummaryDict


class SearchUsersResponse(SdkBaseModel):
    users: Optional[list[UserSearchSummary]] = Field(default=UNSET, alias="Users")
    """Information about the users."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of users who matched your search query."""


class SearchUsersResponseDict(TypedDict):
    users: NotRequired[list[UserSearchSummaryDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

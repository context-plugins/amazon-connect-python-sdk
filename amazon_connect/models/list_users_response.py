from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_summary import UserSummary, UserSummaryDict


class ListUsersResponse(SdkBaseModel):
    user_summary_list: Optional[list[UserSummary]] = Field(default=UNSET, alias="UserSummaryList")
    """Information about the users."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListUsersResponseDict(TypedDict):
    user_summary_list: NotRequired[list[UserSummaryDict]]
    next_token: NotRequired[str]

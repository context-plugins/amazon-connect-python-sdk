from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_data import UserData, UserDataDict


class GetCurrentUserDataResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    user_data_list: Optional[list[UserData]] = Field(default=UNSET, alias="UserDataList")
    """A list of the user data that is returned."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total count of the result, regardless of the current page size."""


class GetCurrentUserDataResponseDict(TypedDict):
    next_token: NotRequired[str]
    user_data_list: NotRequired[list[UserDataDict]]
    approximate_total_count: NotRequired[int]

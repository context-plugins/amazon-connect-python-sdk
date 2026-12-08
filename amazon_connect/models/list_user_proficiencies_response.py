from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .user_proficiency import UserProficiency, UserProficiencyDict


class ListUserProficienciesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    user_proficiency_list: Optional[list[UserProficiency]] = Field(default=UNSET, alias="UserProficiencyList")
    """Information about the user proficiencies."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time that the user's proficiencies are were modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The region in which a user's proficiencies were last modified."""


class ListUserProficienciesResponseDict(TypedDict):
    next_token: NotRequired[str]
    user_proficiency_list: NotRequired[list[UserProficiencyDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

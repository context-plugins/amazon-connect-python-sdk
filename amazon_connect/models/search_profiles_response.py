from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile import Profile, ProfileDict


class SearchProfilesResponse(SdkBaseModel):
    items: Optional[list[Profile]] = Field(default=UNSET, alias="Items")
    """The list of Profiles matching the search criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous SearchProfiles API call."""


class SearchProfilesResponseDict(TypedDict):
    items: NotRequired[list[ProfileDict]]
    next_token: NotRequired[str]

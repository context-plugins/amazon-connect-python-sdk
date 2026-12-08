from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_item import SecurityProfileItem, SecurityProfileItemDict


class ListEntitySecurityProfilesResponse(SdkBaseModel):
    security_profiles: Optional[list[SecurityProfileItem]] = Field(default=UNSET, alias="SecurityProfiles")
    """List of Security Profile Object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListEntitySecurityProfilesResponseDict(TypedDict):
    security_profiles: NotRequired[list[SecurityProfileItemDict]]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_search_summary import SecurityProfileSearchSummary, SecurityProfileSearchSummaryDict


class SearchSecurityProfilesResponse(SdkBaseModel):
    security_profiles: Optional[list[SecurityProfileSearchSummary]] = Field(default=UNSET, alias="SecurityProfiles")
    """Information about the security profiles."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of security profiles which matched your search query."""


class SearchSecurityProfilesResponseDict(TypedDict):
    security_profiles: NotRequired[list[SecurityProfileSearchSummaryDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

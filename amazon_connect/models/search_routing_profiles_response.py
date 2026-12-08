from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_profile import RoutingProfile, RoutingProfileDict


class SearchRoutingProfilesResponse(SdkBaseModel):
    routing_profiles: Optional[list[RoutingProfile]] = Field(default=UNSET, alias="RoutingProfiles")
    """Information about the routing profiles."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of routing profiles which matched your search query."""


class SearchRoutingProfilesResponseDict(TypedDict):
    routing_profiles: NotRequired[list[RoutingProfileDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

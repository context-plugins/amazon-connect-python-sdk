from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_profile_summary import RoutingProfileSummary, RoutingProfileSummaryDict


class ListRoutingProfilesResponse(SdkBaseModel):
    routing_profile_summary_list: Optional[list[RoutingProfileSummary]] = Field(
        default=UNSET, alias="RoutingProfileSummaryList"
    )
    """Information about the routing profiles."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListRoutingProfilesResponseDict(TypedDict):
    routing_profile_summary_list: NotRequired[list[RoutingProfileSummaryDict]]
    next_token: NotRequired[str]

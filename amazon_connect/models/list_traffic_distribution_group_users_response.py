from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_distribution_group_user_summary import (
    TrafficDistributionGroupUserSummary,
    TrafficDistributionGroupUserSummaryDict,
)


class ListTrafficDistributionGroupUsersResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    traffic_distribution_group_user_summary_list: Optional[list[TrafficDistributionGroupUserSummary]] = Field(
        default=UNSET, alias="TrafficDistributionGroupUserSummaryList"
    )
    """A list of traffic distribution group users."""


class ListTrafficDistributionGroupUsersResponseDict(TypedDict):
    next_token: NotRequired[str]
    traffic_distribution_group_user_summary_list: NotRequired[list[TrafficDistributionGroupUserSummaryDict]]

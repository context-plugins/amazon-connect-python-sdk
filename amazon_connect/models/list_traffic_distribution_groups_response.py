from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_distribution_group_summary import TrafficDistributionGroupSummary, TrafficDistributionGroupSummaryDict


class ListTrafficDistributionGroupsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    traffic_distribution_group_summary_list: Optional[list[TrafficDistributionGroupSummary]] = Field(
        default=UNSET, alias="TrafficDistributionGroupSummaryList"
    )
    """A list of traffic distribution groups."""


class ListTrafficDistributionGroupsResponseDict(TypedDict):
    next_token: NotRequired[str]
    traffic_distribution_group_summary_list: NotRequired[list[TrafficDistributionGroupSummaryDict]]

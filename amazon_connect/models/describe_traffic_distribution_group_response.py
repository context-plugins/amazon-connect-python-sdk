from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_distribution_group import TrafficDistributionGroup, TrafficDistributionGroupDict


class DescribeTrafficDistributionGroupResponse(SdkBaseModel):
    traffic_distribution_group: Optional[TrafficDistributionGroup] = Field(
        default=UNSET, alias="TrafficDistributionGroup"
    )


class DescribeTrafficDistributionGroupResponseDict(TypedDict):
    traffic_distribution_group: NotRequired[TrafficDistributionGroupDict]

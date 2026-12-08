from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .routing_profile_queue_config_summary import RoutingProfileQueueConfigSummary, RoutingProfileQueueConfigSummaryDict


class ListRoutingProfileQueuesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    routing_profile_queue_config_summary_list: Optional[list[RoutingProfileQueueConfigSummary]] = Field(
        default=UNSET, alias="RoutingProfileQueueConfigSummaryList"
    )
    """Information about the routing profiles."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ListRoutingProfileQueuesResponseDict(TypedDict):
    next_token: NotRequired[str]
    routing_profile_queue_config_summary_list: NotRequired[list[RoutingProfileQueueConfigSummaryDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

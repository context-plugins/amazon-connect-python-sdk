from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .quick_connect_summary import QuickConnectSummary, QuickConnectSummaryDict


class ListQueueQuickConnectsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    quick_connect_summary_list: Optional[list[QuickConnectSummary]] = Field(
        default=UNSET, alias="QuickConnectSummaryList"
    )
    """Information about the quick connects."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ListQueueQuickConnectsResponseDict(TypedDict):
    next_token: NotRequired[str]
    quick_connect_summary_list: NotRequired[list[QuickConnectSummaryDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]

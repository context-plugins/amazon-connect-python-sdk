from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_search_summary import NotificationSearchSummary, NotificationSearchSummaryDict


class SearchNotificationsResponse(SdkBaseModel):
    notifications: Optional[list[NotificationSearchSummary]] = Field(default=UNSET, alias="Notifications")
    """A list of notifications matching the search criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. If present, there are more results available."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate total number of notifications matching the search criteria."""


class SearchNotificationsResponseDict(TypedDict):
    notifications: NotRequired[list[NotificationSearchSummaryDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]

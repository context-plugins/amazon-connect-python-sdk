from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification import Notification, NotificationDict


class ListNotificationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. If present, there are more results available."""

    notification_summary_list: list[Notification] = Field(alias="NotificationSummaryList")
    """A list of notification summaries."""


class ListNotificationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    notification_summary_list: list[NotificationDict]

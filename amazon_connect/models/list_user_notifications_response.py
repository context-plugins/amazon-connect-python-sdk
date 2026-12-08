from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_notification_summary import UserNotificationSummary, UserNotificationSummaryDict


class ListUserNotificationsResponse(SdkBaseModel):
    user_notifications: Optional[list[UserNotificationSummary]] = Field(default=UNSET, alias="UserNotifications")
    """A list of notifications sent to the specified user."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. If present, there are more results available."""


class ListUserNotificationsResponseDict(TypedDict):
    user_notifications: NotRequired[list[UserNotificationSummaryDict]]
    next_token: NotRequired[str]

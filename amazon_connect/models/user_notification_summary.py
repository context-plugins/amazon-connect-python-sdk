from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.notification_status import NotificationStatusOrStr
from .enums.priority_user_notification_summary import PriorityUserNotificationSummaryOrStr
from .enums.source_amazon_connect_service_notifications_api import SourceAmazonConnectServiceNotificationsApiOrStr


class UserNotificationSummary(SdkBaseModel):
    notification_id: Optional[str] = Field(default=UNSET, alias="NotificationId")
    """The unique identifier for the notification."""

    notification_status: Optional[NotificationStatusOrStr] = Field(default=UNSET, alias="NotificationStatus")
    """The status of the notification for this user. Valid values are READ, UNREAD, and HIDDEN."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Amazon Connect instance."""

    recipient_id: Optional[str] = Field(default=UNSET, alias="RecipientId")
    """The identifier of the recipient user."""

    content: Optional[dict[str, str]] = Field(default=UNSET, alias="Content")
    """The localized content of the notification."""

    priority: Optional[PriorityUserNotificationSummaryOrStr] = Field(default=UNSET, alias="Priority")
    """The priority level of the notification."""

    source: Optional[SourceAmazonConnectServiceNotificationsApiOrStr] = Field(default=UNSET, alias="Source")
    """The source that created the notification. Valid values are CUSTOMER, RULES, and SYSTEM."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the notification was created."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the notification expires."""


class UserNotificationSummaryDict(TypedDict):
    notification_id: NotRequired[str]
    notification_status: NotRequired[NotificationStatusOrStr]
    instance_id: NotRequired[str]
    recipient_id: NotRequired[str]
    content: NotRequired[dict[str, str]]
    priority: NotRequired[PriorityUserNotificationSummaryOrStr]
    source: NotRequired[SourceAmazonConnectServiceNotificationsApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    expires_at: NotRequired[RFC3339DateTime]

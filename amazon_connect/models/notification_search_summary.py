from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.priority_user_notification_summary import PriorityUserNotificationSummaryOrStr


class NotificationSearchSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the notification."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the notification."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Amazon Connect instance."""

    content: Optional[dict[str, str]] = Field(default=UNSET, alias="Content")
    """The localized content of the notification."""

    priority: Optional[PriorityUserNotificationSummaryOrStr] = Field(default=UNSET, alias="Priority")
    """The priority level of the notification."""

    recipients: Optional[list[str]] = Field(default=UNSET, alias="Recipients")
    """A list of recipient Amazon Resource Names (ARNs)."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the notification was created."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the notification expires."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The AWS Region where the notification was last modified."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when the notification was last modified."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the notification."""


class NotificationSearchSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    instance_id: NotRequired[str]
    content: NotRequired[dict[str, str]]
    priority: NotRequired[PriorityUserNotificationSummaryOrStr]
    recipients: NotRequired[list[str]]
    created_at: NotRequired[RFC3339DateTime]
    expires_at: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]

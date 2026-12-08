from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.priority_notifications_request import PriorityNotificationsRequestOrStr


class NotificationsRequest(SdkBaseModel):
    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the notification should expire and no longer be displayed to users. If not specified, defaults
    to one week from creation."""

    recipients: list[str] = Field(alias="Recipients")
    """A list of Amazon Resource Names (ARNs) identifying the recipients of the notification. Can include user ARNs or
    instance ARNs to target all users in an instance. Maximum of 200 recipients."""

    priority: Optional[PriorityNotificationsRequestOrStr] = Field(default=UNSET, alias="Priority")
    """The priority level of the notification. Valid values are HIGH and LOW. High priority notifications are displayed
    above low priority notifications."""

    content: dict[str, str] = Field(alias="Content")
    """The localized content of the notification. A map where keys are locale codes and values are the notification text
    in that locale. Content supports links. Maximum 250 characters per locale."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    predefined_notification_id: Optional[str] = Field(default=UNSET, alias="PredefinedNotificationId")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class NotificationsRequestDict(TypedDict):
    expires_at: NotRequired[RFC3339DateTime]
    recipients: list[str]
    priority: NotRequired[PriorityNotificationsRequestOrStr]
    content: dict[str, str]
    tags: NotRequired[dict[str, str]]
    predefined_notification_id: NotRequired[str]
    client_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.priority import PriorityOrStr


class Notification(SdkBaseModel):
    content: Optional[dict[str, str]] = Field(default=UNSET, alias="Content")
    """The localized content of the notification. A map where keys are locale codes and values are the notification text
    in that locale."""

    id: str = Field(alias="Id")
    """The unique identifier for the notification."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the notification."""

    priority: Optional[PriorityOrStr] = Field(default=UNSET, alias="Priority")
    """The priority level of the notification. Valid values are URGENT, HIGH, and LOW."""

    recipients: Optional[list[str]] = Field(default=UNSET, alias="Recipients")
    """A list of Amazon Resource Names (ARNs) identifying the recipients of the notification. Maximum of 200
    recipients."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp when the notification was last modified."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the notification was created."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the notification expires and is no longer displayed to users."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The AWS Region where the notification was last modified."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class NotificationDict(TypedDict):
    content: NotRequired[dict[str, str]]
    id: str
    arn: str
    priority: NotRequired[PriorityOrStr]
    recipients: NotRequired[list[str]]
    last_modified_time: RFC3339DateTime
    created_at: NotRequired[RFC3339DateTime]
    expires_at: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    tags: NotRequired[dict[str, str]]

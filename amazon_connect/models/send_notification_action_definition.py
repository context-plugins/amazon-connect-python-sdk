from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_recipient_type import NotificationRecipientType, NotificationRecipientTypeDict


class SendNotificationActionDefinition(SdkBaseModel):
    delivery_method: Literal["EMAIL"] = Field(default="EMAIL", alias="DeliveryMethod")
    """Notification delivery method."""

    subject: Optional[str] = Field(default=UNSET, alias="Subject")
    """The subject of the email if the delivery method is EMAIL. Supports variable injection. For more information, see
    JSONPath reference in the Connect Customer Administrators Guide."""

    content: str = Field(alias="Content")
    """Notification content. Supports variable injection. For more information, see JSONPath reference in the Connect
    Customer Administrators Guide."""

    content_type: Literal["PLAIN_TEXT"] = Field(default="PLAIN_TEXT", alias="ContentType")
    """Content type format."""

    recipient: NotificationRecipientType = Field(alias="Recipient")
    exclusion: Optional[NotificationRecipientType] = Field(default=UNSET, alias="Exclusion")


class SendNotificationActionDefinitionDict(TypedDict):
    delivery_method: Literal["EMAIL"]
    subject: NotRequired[str]
    content: str
    content_type: Literal["PLAIN_TEXT"]
    recipient: NotificationRecipientTypeDict
    exclusion: NotRequired[NotificationRecipientTypeDict]

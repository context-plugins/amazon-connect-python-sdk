from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.priority_amazon_connect_service_rules_api import PriorityAmazonConnectServiceRulesApiOrStr
from .notification_recipient_type import NotificationRecipientType, NotificationRecipientTypeDict


class SendInAppNotificationActionDefinition(SdkBaseModel):
    content: dict[str, str] = Field(alias="Content")
    """Notification content. Supports variable injection. For more information, see JSONPath reference in the Connect
    Customer Administrators Guide."""

    recipient: NotificationRecipientType = Field(alias="Recipient")
    exclusion: Optional[NotificationRecipientType] = Field(default=UNSET, alias="Exclusion")
    priority: Optional[PriorityAmazonConnectServiceRulesApiOrStr] = Field(default=UNSET, alias="Priority")
    """Notification priority."""


class SendInAppNotificationActionDefinitionDict(TypedDict):
    content: dict[str, str]
    recipient: NotificationRecipientTypeDict
    exclusion: NotRequired[NotificationRecipientTypeDict]
    priority: NotRequired[PriorityAmazonConnectServiceRulesApiOrStr]

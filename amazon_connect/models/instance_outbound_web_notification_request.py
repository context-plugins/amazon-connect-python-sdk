from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .web_notification_content import WebNotificationContent, WebNotificationContentDict
from .web_notification_source import WebNotificationSource, WebNotificationSourceDict
from .widget_destination import WidgetDestination, WidgetDestinationDict


class InstanceOutboundWebNotificationRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    browser_id: str = Field(alias="BrowserId")
    """A unique identifier for the customer's web browser instance to which the notification is being sent."""

    session_id: str = Field(alias="SessionId")
    """A unique identifier for the customer's web session to which the notification is being sent."""

    expires_at: RFC3339DateTime = Field(alias="ExpiresAt")
    """The timestamp, in Unix epoch time format, at which the web notification expires. After this time, the
    notification is no longer delivered to the customer's browser."""

    source: WebNotificationSource = Field(alias="Source")
    destination: WidgetDestination = Field(alias="Destination")
    content: WebNotificationContent = Field(alias="Content")


class InstanceOutboundWebNotificationRequestDict(TypedDict):
    client_token: NotRequired[str]
    browser_id: str
    session_id: str
    expires_at: RFC3339DateTime
    source: WebNotificationSourceDict
    destination: WidgetDestinationDict
    content: WebNotificationContentDict

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .web_notification_context import WebNotificationContext, WebNotificationContextDict


class ChannelContext(SdkBaseModel):
    web_notification_context: Optional[WebNotificationContext] = Field(default=UNSET, alias="webNotificationContext")


class ChannelContextDict(TypedDict):
    web_notification_context: NotRequired[WebNotificationContextDict]

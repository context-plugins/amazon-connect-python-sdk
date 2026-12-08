from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_connect_service_notifications_api import StatusAmazonConnectServiceNotificationsApiOrStr


class UsersNotificationsNotificationIdRequest(SdkBaseModel):
    status: StatusAmazonConnectServiceNotificationsApiOrStr = Field(alias="Status")
    """The new status for the notification. Valid values are READ, UNREAD, and HIDDEN."""


class UsersNotificationsNotificationIdRequestDict(TypedDict):
    status: StatusAmazonConnectServiceNotificationsApiOrStr
